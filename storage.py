"""Save and load the player's chip balance as JSON between sessions."""

import json

from game import STARTING_CHIPS

SAVE_FILE = "bankroll.json"


def load_bankroll(path=SAVE_FILE):
    """Return the saved chip count, or STARTING_CHIPS if there is no usable save.

    A missing file, corrupt JSON, a wrong data type, or a balance of 0 or less
    (the player went broke last time) all fall back to a fresh start instead of
    crashing the game.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            chips = json.load(file)["chips"]
    except (OSError, ValueError, KeyError, TypeError):
        return STARTING_CHIPS

    if isinstance(chips, bool) or not isinstance(chips, int) or chips <= 0:
        return STARTING_CHIPS
    return chips


def save_bankroll(chips, path=SAVE_FILE):
    """Write the chip count to disk. Returns True on success, False on failure."""
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump({"chips": chips}, file)
    except OSError:
        return False
    return True
