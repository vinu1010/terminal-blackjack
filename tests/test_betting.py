import pytest

import main
from game import (
    DEALER_WIN,
    PLAYER_BLACKJACK,
    PLAYER_WIN,
    STARTING_CHIPS,
    TIE,
    calculate_payout,
    parse_bet,
)
from helpers import FakeDeck
from player import Dealer, Player


@pytest.fixture(autouse=True)
def no_delay(monkeypatch):
    monkeypatch.setattr(main, "DELAY", 0)


def script_inputs(monkeypatch, *answers):
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(answers))


@pytest.mark.parametrize(
    "outcome, bet, expected",
    [
        (PLAYER_BLACKJACK, 10, 15),   # 3:2
        (PLAYER_BLACKJACK, 5, 7),     # 7.5 rounds down to 7
        (PLAYER_WIN, 10, 10),         # 1:1
        (DEALER_WIN, 10, -10),
        (TIE, 10, 0),
    ],
)
def test_calculate_payout(outcome, bet, expected):
    assert calculate_payout(outcome, bet) == expected


@pytest.mark.parametrize("text, expected", [("10", 10), ("  25 ", 25), ("100", 100), ("1", 1)])
def test_parse_bet_accepts_valid(text, expected):
    assert parse_bet(text, 100) == expected


@pytest.mark.parametrize("text", ["", "abc", "12.5", "-5", "0", "101", "²"])
def test_parse_bet_rejects_invalid(text):
    with pytest.raises(ValueError):
        parse_bet(text, 100)


def test_new_player_starts_with_default_chips_and_no_bet():
    player = Player()
    assert player.chips == STARTING_CHIPS
    assert player.bet == 0


def test_place_bet_rejects_bad_amounts():
    player = Player(chips=50)
    for bad in (0, -1, 51):
        with pytest.raises(ValueError):
            player.place_bet(bad)


def test_settle_updates_chips_and_clears_bet():
    player = Player(chips=100)
    player.place_bet(10)
    assert player.settle(PLAYER_BLACKJACK) == 15
    assert player.chips == 115
    assert player.bet == 0


def test_settle_loss():
    player = Player(chips=100)
    player.place_bet(40)
    player.settle(DEALER_WIN)
    assert player.chips == 60


def test_ask_bet_reprompts_until_valid(monkeypatch, capsys):
    script_inputs(monkeypatch, "abc", "0", "500", "20")
    player = Player(chips=100)
    main.ask_bet(player)
    assert player.bet == 20
    out = capsys.readouterr().out
    assert "whole number" in out and "at least 1" in out and "only have 100" in out


def test_full_round_with_bet_win(monkeypatch):
    script_inputs(monkeypatch)  # player has a natural, no input needed
    player = Player(chips=100)
    player.place_bet(10)
    outcome = main.play_round(player, Dealer(), FakeDeck("9", "8", "A", "K"))
    assert player.settle(outcome) == 15
    assert player.chips == 115
