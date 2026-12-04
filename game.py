"""Pure Blackjack rules (no input() or print()) so they are easy to unit test."""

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
