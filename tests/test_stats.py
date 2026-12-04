import pytest

from game import DEALER_WIN, PLAYER_BLACKJACK, PLAYER_WIN, TIE
from stats import SessionStats


def test_new_stats_are_zero_and_win_rate_is_safe():
    stats = SessionStats()
    assert stats.rounds == 0
    assert stats.win_rate == 0.0   # no division by zero
    assert "Rounds played: 0" in stats.summary()


def test_record_counts_each_outcome():
    stats = SessionStats()
    stats.record(PLAYER_BLACKJACK, 15)
    stats.record(PLAYER_WIN, 10)
    stats.record(DEALER_WIN, -10)
    stats.record(TIE, 0)
    assert (stats.rounds, stats.wins, stats.losses, stats.ties) == (4, 2, 1, 1)
    assert stats.blackjacks == 1
    assert stats.net_chips == 15


def test_win_rate_counts_ties_as_rounds():
    stats = SessionStats()
    stats.record(PLAYER_WIN, 10)
    stats.record(TIE, 0)
    assert stats.win_rate == pytest.approx(50.0)


def test_doubles_are_counted():
    stats = SessionStats()
    stats.record(PLAYER_WIN, 20, doubled=True)
    stats.record(DEALER_WIN, -10, doubled=False)
    assert stats.doubles == 1


def test_summary_formats_net_chips_with_sign():
    stats = SessionStats()
    stats.record(DEALER_WIN, -10)
    assert "Net chips: -10" in stats.summary()
    stats.record(PLAYER_WIN, 30)
    assert "Net chips: +20" in stats.summary()
