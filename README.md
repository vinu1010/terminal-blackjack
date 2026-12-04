# Terminal Blackjack (Extended Fork)

A command-line Blackjack game in Python, forked and extended as a part of the IS 450 Project.

**Upstream (original) project:** [Harkin-13/terminal-blackjack](https://github.com/Harkin-13/terminal-blackjack)
**Author of this fork:** Vinay Bhakta ([@vinu1010](https://github.com/vinu1010))

---

## About the Original Project

The original game lets one player play Blackjack against a computer dealer in the terminal. It is built from a few small classes: `Card` and `Deck` (in `deck.py`) and `Player` and `Dealer` (in `player.py`). Each round, both sides are dealt two cards (one dealer card stays face down), the player chooses to **hit** or **stand**, and the dealer draws until reaching 17. The program then announces the winner and offers another round.

The original had no tests, kept all of its game logic in one top-level script mixed with `input()`/`print()` calls, had no betting, and saved nothing between sessions.

---

## Improvements Implemented

Each improvement was built on its own feature branch and merged into `main` through a pull request.

| # | Branch | Improvement | Pull request |
|---|--------|-------------|--------------|
| 1 | `refactor-and-tests` | Refactor, bug fixes, and unit tests | https://github.com/vinu1010/terminal-blackjack/pull/1 |
| 2 | `betting-bankroll` | Chips, betting, and a saved bankroll | https://github.com/vinu1010/terminal-blackjack/pull/2 |
| 3 | `double-down-stats` | Double down and session statistics | https://github.com/vinu1010/terminal-blackjack/pull/3 |

### 1. Refactor, bug fixes, and pytest unit tests
- Moved the game loop into functions (`play_round()`, `player_turn()`, and others) with an `if __name__ == "__main__":` guard, so the code can be imported and tested.
- Merged the duplicated `Player` and `Dealer` code into a shared `Participant` base class.
- Moved the rules (outcomes, natural Blackjack checks, dealer turn) into a new `game.py` with no `input()` or `print()` calls.
- **Fixed a bug:** reaching 21 by hitting (three or more cards) was treated as an instant Blackjack win, so the dealer never played and a tie was impossible. Only a two-card 21 is now a Blackjack.
- Invalid input now prints an error and asks again, and "Play again?" accepts `y`, `yes`, `n`, or `no`.
- Added 39 pytest tests.

### 2. Chips, betting, and a saved bankroll
- Players start with 100 chips and place a validated whole-number bet each round.
- Payouts: natural Blackjack pays **3:2** (rounded down to a whole chip), a regular win pays **1:1**, a loss costs the bet, and a tie returns the bet.
- The chip balance is saved to `bankroll.json` (`storage.py`) after every round and loaded at startup. A missing, corrupt, or unusable save file falls back to 100 chips instead of crashing.
- If you run out of chips, you can start over with 100.

### 3. Double down and session statistics
- On your first decision of a hand, you can choose **double**: the bet is doubled, you receive exactly one more card, and you stand. It is only offered if you can afford the doubled bet.
- `stats.py` tracks rounds, wins, losses, ties, Blackjacks, double downs, win rate, and net chips. A summary prints when you quit.

### Other changes
- Renamed the entry point from `blackjack.py` to `main.py`.
- Added a `.gitignore` and stopped tracking the `__pycache__` files that were committed in the original.

> **Changes from my Part 1 proposal:** There weren't any major changes with my outline as I had already planned the changes I wanted to do and ended up executing them. There were small tweaks with how I had envisioned it orginally, but the main idea from Part 1 basically stayed the same.

---

## Installation and Running

**Requirements:** Python 3.14.7 and `pytest` (only needed for tests).

```bash
git clone https://github.com/vinu1010/terminal-blackjack.git
cd terminal-blackjack
python main.py
```

Type `play` to start. During a hand, type `hit` or `stand` (and `double` when it is offered). Your chips are saved automatically in `bankroll.json`; delete that file to reset to 100 chips.

**Run the tests:**

```bash
python -m pip install pytest
python -m pytest
```

### Project structure

```
main.py        Game loop and user interface (input/output)
game.py        Pure rules: outcomes, payouts, bet validation, dealer turn
player.py      Participant, Player (chips, bets, double down), Dealer
deck.py        Card and Deck (unchanged from the original)
storage.py     Save and load the chip balance as JSON
stats.py       Session statistics
tests/         pytest test suite
```

---

## Testing

**Automated:** 89 pytest tests, all passing. They cover:
- Hand scoring, including multiple Aces, bust detection, and the two-card Blackjack rule
- Round outcomes, dealer draw-to-17 behavior, and natural Blackjack ties
- A regression test for the 21 bug (hitting to 21 now lets the dealer play)
- Payout math (including 3:2 rounding) and bet validation
- Saving and loading the bankroll, including missing, corrupt, and invalid files
- Double-down eligibility and payouts, and statistics tracking

The tests use scripted fake cards and simulated keyboard input, so they are fast and repeatable and do not depend on random shuffling.

**Manual:** I played full games from the terminal to check bad-input handling, betting limits, saving and reloading chips between launches, double-down prompts, and the end-of-session summary.


## Known Limitations

- Not implemented: split, insurance, and surrender.
- A 3:2 payout on an odd bet rounds down (a bet of 5 wins 7 chips).
- The deck is reset and reshuffled every round, as in the original.
- Statistics cover only the current session and are not saved.
- `bankroll.json` is plain text, so anyone can edit their chip count.
- The tests do not exercise the real `Deck` class or the full `main()` startup flow.

---

## Use of Generative AI

I used Claude (Anthropic) for code debugging as well as helping me with formatting the code in an organized manner. I also used it help organize this readme and make it looks nice with the use of the bold/comment elements. Throughout the process of coding I ran into issues and would use Claude to help me figure out where it was specifally occuring. I also had it run tests for me as well so that it could go through debugging it faster. 

---

## License

This fork keeps the license of the original project. See [LICENSE](LICENSE).
