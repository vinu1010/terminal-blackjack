import pytest

from helpers import FakeDeck, hand_of
from player import Dealer, Player


def make_player(*ranks):
    player = Player()
    player.hand = hand_of(*ranks)
    return player


@pytest.mark.parametrize(
    "ranks, expected",
    [
        (["K", "5"], 15),
        (["A", "K"], 21),          # Ace counts as 11
        (["A", "A", "9"], 21),     # one Ace drops to 1
        (["A", "5", "K"], 16),     # Ace has to drop to 1
        (["K", "Q", "5"], 25),     # bust
        (["A", "A", "A", "A"], 14),
    ],
)
def test_get_score(ranks, expected):
    assert make_player(*ranks).get_score() == expected


def test_is_bust():
    assert make_player("K", "Q", "5").is_bust()
    assert not make_player("K", "Q").is_bust()


def test_blackjack_needs_exactly_two_cards():
    assert make_player("A", "K").has_blackjack()
    assert not make_player("7", "7", "7").has_blackjack()  # 21, but not a natural


def test_draw_card_adds_to_hand_and_returns_card():
    player = Player()
    drawn = player.draw_card(FakeDeck("9"))
    assert player.hand == [drawn]


def test_reset_hand():
    player = make_player("K", "5")
    player.reset_hand()
    assert player.hand == []


def test_player_and_dealer_hands_are_independent():
    player, dealer = Player(), Dealer()
    player.draw_card(FakeDeck("9"))
    assert dealer.hand == []


@pytest.mark.parametrize(
    "ranks, should_draw",
    [(["10", "6"], True), (["10", "7"], False), (["A", "6"], False), (["2", "3"], True)],
)
def test_dealer_should_draw(ranks, should_draw):
    dealer = Dealer()
    dealer.hand = hand_of(*ranks)
    assert dealer.should_draw() is should_draw
