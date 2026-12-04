"""Player and Dealer classes.

Player and Dealer used to be two identical copies of the same code. The shared
hand logic now lives in one base class (Participant) so a fix only has to be
made once.
"""

from game import STARTING_CHIPS, calculate_payout

DEALER_STANDS_ON = 17  # the dealer must draw while their score is below this


class Participant:
    """Anything that holds a hand of cards."""

    def __init__(self):
        self.hand = []

    def draw_card(self, deck):
        """Take one card from the deck, add it to the hand, and return it."""
        card = deck.shuffle()
        self.hand.append(card)
        return card

    def get_score(self):
        """Return the best hand total, counting Aces as 11 or 1 as needed."""
        total = 0
        ace_count = 0

        for card in self.hand:
            total += card.value
            if card.rank == "A":
                ace_count += 1

        # Convert Aces from 11 to 1 while we're over 21
        while total > 21 and ace_count > 0:
            total -= 10
            ace_count -= 1

        return total

    def reset_hand(self):
        self.hand = []

    def is_bust(self):
        return self.get_score() > 21

    def has_blackjack(self):
        """A 'natural' Blackjack is 21 with exactly two cards."""
        return len(self.hand) == 2 and self.get_score() == 21


class Player(Participant):
    """The human player, who now has a chip balance and a current bet."""

    def __init__(self, chips=STARTING_CHIPS):
        super().__init__()
        self.chips = chips
        self.bet = 0
        self.doubled = False  # did this round's bet get doubled?

    def place_bet(self, amount):
        """Set the wager for the next round (must be 1..chips)."""
        if amount < 1 or amount > self.chips:
            raise ValueError(f"Bet must be between 1 and {self.chips} chips.")
        self.bet = amount
        self.doubled = False

    def can_double_down(self):
        """Only on the first decision (2 cards) and only if the doubled bet is affordable."""
        return len(self.hand) == 2 and self.bet > 0 and self.chips >= self.bet * 2

    def double_down(self, deck):
        """Double the bet, take exactly one more card, and return it."""
        if not self.can_double_down():
            raise ValueError("You can't double down right now.")
        self.bet *= 2
        self.doubled = True
        return self.draw_card(deck)

    def settle(self, outcome):
        """Apply the round result to the chip balance and return the change."""
        change = calculate_payout(outcome, self.bet)
        self.chips += change
        self.bet = 0
        return change


class Dealer(Participant):
    """The computer dealer, who follows the fixed 'draw below 17' rule."""

    def should_draw(self):
        return self.get_score() < DEALER_STANDS_ON
