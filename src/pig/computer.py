"""Computer players for Pig."""

from pig.game import PigGame


class HoldAt:
    """
    A strategy that holds when the turn total reaches the limit or when holding is enough to win."""

    def __init__(self, limit: int = 20) -> None:
        """Creates a strategy with a chosen limit (20 as a standard)"""
        self.limit = limit

    def wants_to_roll(self, game: PigGame) -> bool:
        """Decide if the computer wants to throw the die again or hold."""
        reached_the_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal

        return not (reached_the_limit or holding_wins)


def play_turn(game, strategy):
    rolls = []
    current = game.player

    while strategy.wants_to_roll(game):
        rolls.append(game.roll())
        if game.player != current:
            break

    if game.player == current:
        game.hold()

    return rolls
