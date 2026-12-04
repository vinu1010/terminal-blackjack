import pytest

from game import (
    DEALER_WIN,
    PLAYER_BLACKJACK,
    PLAYER_WIN,
    TIE,
    determine_outcome,
    initial_outcome,
    play_dealer_turn,
)
from helpers import FakeDeck, hand_of
from player import Dealer, Player


def setup_hands(player_ranks, dealer_ranks):
    player, dealer = Player(), Dealer()
    player.hand = hand_of(*player_ranks)
    dealer.hand = hand_of(*dealer_ranks)
    return player, dealer


@pytest.mark.parametrize(
    "player_score, dealer_score, expected",
    [
        (20, 18, PLAYER_WIN),
        (18, 20, DEALER_WIN),
        (19, 19, TIE),
        (22, 18, DEALER_WIN),   # player bust
        (18, 22, PLAYER_WIN),   # dealer bust
        (22, 23, DEALER_WIN),   # both bust: player busts first, dealer wins
    ],
)
def test_determine_outcome(player_score, dealer_score, expected):
    assert determine_outcome(player_score, dealer_score) == expected


def test_initial_outcome_player_blackjack():
    player, dealer = setup_hands(["A", "K"], ["9", "8"])
    assert initial_outcome(player, dealer) == PLAYER_BLACKJACK


def test_initial_outcome_dealer_blackjack():
    player, dealer = setup_hands(["9", "8"], ["A", "Q"])
    assert initial_outcome(player, dealer) == DEALER_WIN


def test_initial_outcome_both_blackjack_is_tie():
    player, dealer = setup_hands(["A", "K"], ["A", "Q"])
    assert initial_outcome(player, dealer) == TIE


def test_initial_outcome_none_when_no_naturals():
    player, dealer = setup_hands(["9", "8"], ["10", "7"])
    assert initial_outcome(player, dealer) is None


def test_dealer_draws_until_seventeen():
    dealer = Dealer()
    dealer.hand = hand_of("K", "5")      # 15
    deck = FakeDeck("2", "3")            # 15 + 2 = 17 -> stops
    drawn = []
    play_dealer_turn(dealer, deck, on_draw=drawn.append)
    assert dealer.get_score() == 17
    assert len(drawn) == 1
    assert len(deck.cards) == 1          # the "3" was never drawn


def test_dealer_stands_on_seventeen_without_drawing():
    dealer = Dealer()
    dealer.hand = hand_of("K", "7")
    deck = FakeDeck("5")
    play_dealer_turn(dealer, deck)
    assert len(deck.cards) == 1
