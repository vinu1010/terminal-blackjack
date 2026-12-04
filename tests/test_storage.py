import json

import pytest

from game import STARTING_CHIPS
from storage import load_bankroll, save_bankroll


def test_round_trip(tmp_path):
    path = tmp_path / "bank.json"
    assert save_bankroll(250, path) is True
    assert load_bankroll(path) == 250


def test_missing_file_gives_starting_chips(tmp_path):
    assert load_bankroll(tmp_path / "nope.json") == STARTING_CHIPS


def test_corrupt_json_gives_starting_chips(tmp_path):
    path = tmp_path / "bank.json"
    path.write_text("{not valid json")
    assert load_bankroll(path) == STARTING_CHIPS


@pytest.mark.parametrize("data", [{}, {"chips": "lots"}, {"chips": 12.5}, {"chips": True},
                                  {"chips": 0}, {"chips": -30}, [1, 2, 3], "text"])
def test_unusable_saves_give_starting_chips(tmp_path, data):
    path = tmp_path / "bank.json"
    path.write_text(json.dumps(data))
    assert load_bankroll(path) == STARTING_CHIPS


def test_save_failure_returns_false(tmp_path):
    bad_path = tmp_path / "missing_folder" / "bank.json"
    assert save_bankroll(100, bad_path) is False
