"""Session statistics: wins, losses, ties, win rate, and net chips."""

from game import DEALER_WIN, PLAYER_BLACKJACK, PLAYER_WIN, TIE


class SessionStats:
    def __init__(self):
        self.rounds = 0
        self.wins = 0
        self.losses = 0
        self.ties = 0
        self.blackjacks = 0
        self.doubles = 0
        self.net_chips = 0

    def record(self, outcome, change, doubled=False):
        """Add one finished round. `change` is the chip change from player.settle()."""
        self.rounds += 1
        self.net_chips += change
        if doubled:
            self.doubles += 1

        if outcome == PLAYER_BLACKJACK:
            self.wins += 1
            self.blackjacks += 1
        elif outcome == PLAYER_WIN:
            self.wins += 1
        elif outcome == DEALER_WIN:
            self.losses += 1
        elif outcome == TIE:
            self.ties += 1

    @property
    def win_rate(self):
        """Percent of rounds won (ties count as rounds played). 0.0 if none played."""
        if self.rounds == 0:
            return 0.0
        return self.wins / self.rounds * 100

    def summary(self):
        return "\n".join(
            [
                "SESSION STATISTICS",
                "------------------",
                f"Rounds played: {self.rounds}",
                f"Wins: {self.wins} (including {self.blackjacks} Blackjack)",
                f"Losses: {self.losses}",
                f"Ties: {self.ties}",
                f"Win rate: {self.win_rate:.1f}%",
                f"Double downs: {self.doubles}",
                f"Net chips: {self.net_chips:+d}",
            ]
        )
