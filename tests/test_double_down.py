import pytest

import main
from game import DEALER_WIN, PLAYER_WIN
from helpers import FakeDeck, hand_of
from player import Dealer, Player


@pytest.fixture(autouse=True)
def no_delay(monkeypatch):
    monkeypatch.setattr(main, "DELAY", 0)


def script_inputs(monkeypatch, *answers):
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(answers))


def player_with(chips, bet, *ranks):
    player = Player(chips=chips)
    player.place_bet(bet)
    player.hand = hand_of(*ranks)
    return player


def test_can_double_with_two_cards_and_enough_chips():
    assert player_with(100, 10, "5", "6").can_double_down()


def test_cannot_double_without_enough_chips():
    assert not player_with(15, 10, "5", "6").can_double_down()   # needs 20


def test_can_double_with_exactly_enough_chips():
    assert player_with(20, 10, "5", "6").can_double_down()


def test_cannot_double_after_hitting():
    assert not player_with(100, 10, "5", "6", "2").can_double_down()


def test_cannot_double_without_a_bet():
    player = Player(chips=100)
    player.hand = hand_of("5", "6")
    assert not player.can_double_down()


def test_double_down_doubles_bet_draws_one_card_and_flags_it():
    player = player_with(100, 10, "5", "6")
    player.double_down(FakeDeck("10"))
    assert player.bet == 20
    assert len(player.hand) == 3
    assert player.doubled is True


def test_double_down_raises_when_not_allowed():
    player = player_with(15, 10, "5", "6")
    with pytest.raises(ValueError):
        player.double_down(FakeDeck("10"))


def test_new_bet_resets_doubled_flag():
    player = player_with(100, 10, "5", "6")
    player.double_down(FakeDeck("2"))
    player.settle(DEALER_WIN)
    player.place_bet(5)
    assert player.doubled is False


def test_round_with_winning_double_pays_double(monkeypatch):
    script_inputs(monkeypatch, "double")
    player = Player(chips=100)
    player.place_bet(10)
    # dealer 9+8=17; player 5+6=11, doubles into a 10 -> 21
    outcome = main.play_round(player, Dealer(), FakeDeck("9", "8", "5", "6", "10"))
    assert outcome == PLAYER_WIN
    assert player.settle(outcome) == 20
    assert player.chips == 120


def test_round_with_losing_double_loses_double(monkeypatch):
    script_inputs(monkeypatch, "double")
    player = Player(chips=100)
    player.place_bet(10)
    # dealer 10+8=18; player 5+6=11, doubles into a 2 -> 13
    outcome = main.play_round(player, Dealer(), FakeDeck("10", "8", "5", "6", "2"))
    assert outcome == DEALER_WIN
    assert player.settle(outcome) == -20
    assert player.chips == 80


def test_double_is_not_offered_after_a_hit(monkeypatch, capsys):
    script_inputs(monkeypatch, "hit", "double", "stand")
    player = Player(chips=100)
    player.place_bet(10)
    main.play_round(player, Dealer(), FakeDeck("10", "8", "2", "3", "2"))
    out = capsys.readouterr().out
    assert "Please enter one of: hit, stand." in out   # "double" rejected on 2nd decision
    assert player.bet == 10
