"""Terminal Blackjack: command-line game loop."""

import time

from deck import Deck
from game import (
    DEALER_WIN,
    MESSAGES,
    STARTING_CHIPS,
    determine_outcome,
    initial_outcome,
    parse_bet,
    play_dealer_turn,
)
from player import Dealer, Player
from storage import load_bankroll, save_bankroll

DELAY = 1  # seconds between steps (tests set this to 0)


def pause():
    time.sleep(DELAY)


def show_hand(name, hand):
    print(f"\n{name}'s hand:")
    for card in hand:
        print(card)


def ask_choice(prompt, valid):
    """Keep asking until the answer is one of the valid options."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in valid:
            return answer
        print(f"Please enter one of: {', '.join(valid)}.")


def ask_yes_no(prompt):
    return ask_choice(prompt, ("yes", "y", "no", "n")) in ("yes", "y")


def ask_bet(player):
    """Keep asking until the player enters a valid bet, then place it."""
    while True:
        text = input(f"\nYou have {player.chips} chips. Enter your bet: ")
        try:
            amount = parse_bet(text, player.chips)
        except ValueError as error:
            print(error)
            continue
        player.place_bet(amount)
        return


def describe_result(change):
    if change > 0:
        return f"You won {change} chips."
    if change < 0:
        return f"You lost {-change} chips."
    return "Your bet was returned."


def player_turn(player, deck):
    """Run the hit/stand loop. Ends on stand, bust, or reaching 21."""
    while True:
        # A bust or exactly 21 ends the turn automatically (you can't improve on 21).
        if player.get_score() >= 21:
            return

        choice = ask_choice("Enter 'hit' or 'stand': ", ("hit", "stand"))
        if choice == "stand":
            return

        player.draw_card(deck)
        show_hand("Player", player.hand)
        print("Player score:", player.get_score())


def play_round(player, dealer, deck):
    """Play one full round and return the outcome constant."""
    print("\n" + "-" * 40)
    dealer.reset_hand()
    player.reset_hand()
    deck.reset_deck()

    dealer.draw_card(deck)
    dealer.draw_card(deck)
    pause()

    print("\nDealer's Hand:")
    print(dealer.hand[0])
    print("Second card is face down")
    pause()

    player.draw_card(deck)
    player.draw_card(deck)
    show_hand("Player", player.hand)
    print("Player score:", player.get_score())
    pause()

    outcome = initial_outcome(player, dealer)
    if outcome is not None:
        if dealer.has_blackjack():
            print("\nDealer has Blackjack!")
        show_hand("Dealer", dealer.hand)
    else:
        player_turn(player, deck)
        pause()
        show_hand("Dealer", dealer.hand)

        if player.is_bust():
            print("You bust!")
            outcome = DEALER_WIN
        else:
            play_dealer_turn(dealer, deck, on_draw=lambda card: print("Dealer draws:", card))
            if dealer.is_bust():
                print("Dealer busts!")
            outcome = determine_outcome(player.get_score(), dealer.get_score())

    print(MESSAGES[outcome])
    print(f"\nFinal Scores — You: {player.get_score()} | Dealer: {dealer.get_score()}")
    return outcome


def main():
    while True:
        start_game = input("Type 'play' to begin a new game: ").strip().lower()
        if start_game == "play":
            break

    dealer = Dealer()
    player = Player(chips=load_bankroll())
    deck = Deck()
    print(f"You are starting with {player.chips} chips.")

    while True:
        ask_bet(player)
        outcome = play_round(player, dealer, deck)
        change = player.settle(outcome)
        print(describe_result(change))
        print(f"Chips: {player.chips}")

        if not save_bankroll(player.chips):
            print("Warning: could not save your chips to disk.")

        if player.chips == 0:
            print("You're out of chips!")
            if ask_yes_no(f"Start over with {STARTING_CHIPS} chips? (yes/no): "):
                player.chips = STARTING_CHIPS
                save_bankroll(player.chips)
                continue
            break

        if not ask_yes_no("Play again? (yes/no): "):
            break

    print(f"Thanks for playing! You finished with {player.chips} chips.")


if __name__ == "__main__":
    main()
