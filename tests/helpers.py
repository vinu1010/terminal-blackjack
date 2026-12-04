"""Fake cards and decks so tests never depend on randomness or on deck.py."""

from dataclasses import dataclass


@dataclass
class FakeCard:
    rank: str
    value: int

    def __str__(self):
        return f"{self.rank} (test card)"


def card(rank):
    if rank == "A":
        value = 11
    elif rank in ("J", "Q", "K"):
        value = 10
    else:
        value = int(rank)
    return FakeCard(rank, value)


def hand_of(*ranks):
    return [card(rank) for rank in ranks]


class FakeDeck:
    """Deals cards in exactly the order given. Deal order in a round is:
    dealer, dealer, player, player, then any hits/draws."""

    def __init__(self, *ranks):
        self.cards = [card(rank) for rank in ranks]

    def shuffle(self):
        return self.cards.pop(0)

    def reset_deck(self):
        pass
