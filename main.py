"""Terminal Blackjack: command-line game loop."""

import time

from deck import Deck
from game import (
    DEALER_WIN,
    MESSAGES,
    determine_outcome,
    initial_outcome,
    play_dealer_turn,
)
from player import Dealer, Player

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
    player = Player()
    deck = Deck()

    while True:
        play_round(player, dealer, deck)
        if not ask_yes_no("Play again? (yes/no): "):
            break


if __name__ == "__main__":
    main()
