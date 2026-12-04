"""Round-level tests: scripted cards + scripted keyboard input."""

import pytest

import main
from game import DEALER_WIN, PLAYER_BLACKJACK, PLAYER_WIN, TIE
from helpers import FakeDeck
from player import Dealer, Player


@pytest.fixture(autouse=True)
def no_delay(monkeypatch):
    monkeypatch.setattr(main, "DELAY", 0)


def script_inputs(monkeypatch, *answers):
    """Feed the given answers to input(); running out raises StopIteration."""
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(answers))


def run_round(*ranks):
    return main.play_round(Player(), Dealer(), FakeDeck(*ranks))


# Deck order: dealer, dealer, player, player, then hits/draws.

def test_player_natural_blackjack_wins_without_any_input(monkeypatch):
    script_inputs(monkeypatch)  # no answers allowed
    assert run_round("9", "8", "A", "K") == PLAYER_BLACKJACK


def test_dealer_natural_blackjack_wins(monkeypatch):
    script_inputs(monkeypatch)
    assert run_round("A", "K", "9", "8") == DEALER_WIN


def test_both_naturals_tie(monkeypatch):
    script_inputs(monkeypatch)
    assert run_round("A", "K", "A", "Q") == TIE


def test_hitting_to_21_is_not_an_instant_win_and_dealer_still_plays(monkeypatch):
    """Regression test for the old bug: 3-card 21 used to skip the dealer's turn."""
    script_inputs(monkeypatch, "hit")
    # dealer 10+6=16 must draw a 5 -> 21; player 5+6+10 = 21 -> tie
    assert run_round("10", "6", "5", "6", "10", "5") == TIE


def test_hitting_to_21_beats_a_lower_dealer_total(monkeypatch):
    script_inputs(monkeypatch, "hit")
    assert run_round("9", "8", "5", "6", "10") == PLAYER_WIN


def test_player_bust_loses(monkeypatch):
    script_inputs(monkeypatch, "hit")
    assert run_round("9", "8", "K", "6", "K") == DEALER_WIN


def test_dealer_bust_means_player_wins(monkeypatch):
    script_inputs(monkeypatch, "stand")
    # dealer 10+6 draws K -> 26 bust; player stands on 17
    assert run_round("10", "6", "K", "7", "K") == PLAYER_WIN


def test_invalid_input_shows_error_then_accepts_valid_answer(monkeypatch, capsys):
    script_inputs(monkeypatch, "maybe", "", "stand")
    assert run_round("10", "8", "K", "7") == DEALER_WIN
    assert "Please enter one of" in capsys.readouterr().out


@pytest.mark.parametrize("answer, expected", [("y", True), ("YES", True), ("n", False), ("no", False)])
def test_ask_yes_no(monkeypatch, answer, expected):
    script_inputs(monkeypatch, answer)
    assert main.ask_yes_no("? ") is expected
