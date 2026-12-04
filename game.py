"""Pure Blackjack rules (no input() or print()) so they are easy to unit test."""

STARTING_CHIPS = 100

PLAYER_BLACKJACK = "player_blackjack"
PLAYER_WIN = "player_win"
DEALER_WIN = "dealer_win"
TIE = "tie"

MESSAGES = {
    PLAYER_BLACKJACK: "Blackjack! You win!",
    PLAYER_WIN: "You win!",
    DEALER_WIN: "Dealer wins!",
    TIE: "It's a tie!",
}


def initial_outcome(player, dealer):
    """Check both starting hands for a natural Blackjack.

    Returns an outcome constant if the round is already decided, otherwise None.
    """
    player_natural = player.has_blackjack()
    dealer_natural = dealer.has_blackjack()

    if player_natural and dealer_natural:
        return TIE
    if dealer_natural:
        return DEALER_WIN
    if player_natural:
        return PLAYER_BLACKJACK
    return None


def determine_outcome(player_score, dealer_score):
    """Compare final scores (busts included) and return an outcome constant."""
    if player_score > 21:
        return DEALER_WIN
    if dealer_score > 21:
        return PLAYER_WIN
    if player_score > dealer_score:
        return PLAYER_WIN
    if dealer_score > player_score:
        return DEALER_WIN
    return TIE


def play_dealer_turn(dealer, deck, on_draw=None):
    """Let the dealer draw until they must stand. on_draw(card) is called per draw."""
    while dealer.should_draw():
        card = dealer.draw_card(deck)
        if on_draw is not None:
            on_draw(card)


def calculate_payout(outcome, bet):
    """Return the chip change for a finished round (negative means a loss).

    A natural Blackjack pays 3:2 (rounded down to a whole chip), a regular win
    pays 1:1, a loss costs the bet, and a tie returns the bet (no change).
    """
    if outcome == PLAYER_BLACKJACK:
        return bet * 3 // 2
    if outcome == PLAYER_WIN:
        return bet
    if outcome == DEALER_WIN:
        return -bet
    return 0


def parse_bet(text, chips):
    """Turn typed text into a valid whole-number bet, or raise ValueError(message)."""
    text = text.strip()
    if not (text.isascii() and text.isdigit()):
        raise ValueError("Enter a whole number of chips, like 10.")
    bet = int(text)
    if bet < 1:
        raise ValueError("Bet must be at least 1 chip.")
    if bet > chips:
        raise ValueError(f"You only have {chips} chips.")
    return bet
