"""Tests for pig.computer: a computer player for Pig, built test first."""

# The test list. Tick off each item as it turns green, [ ] to [x]:
# HoldAt
#   [X] 1. HoldAt(20) rolls when the turn total is 0
#   [X] 2. HoldAt(20) holds when the turn total is 20
#   [X] 3. HoldAt(20) rolls when the turn total is 19, and holds at 25
#   [X] 4. the limit is 20 by default
#   [X] 5. the limit can be chosen: HoldAt(10) holds at 10
#   [X] 6. holds below the limit when holding wins the game: score 95, turn total 5, goal 100
#   [X] 7. rolls when holding is one short of winning: score 95, turn total 4

# play_turn
#   [X] 8. rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give 22, and it is Bo's turn
#   [X] 9. stops on a 1: dice 5, 1 give a score of 0, and it is Bo's turn
#   [X] 10. returns the values it rolled: dice 6, 6, 6, 4 return [6, 6, 6, 4]
#   [X] 11. can win the game: score 95, a 6, and Ada has won
#   [X] 12. two computer players play a whole game to the end

import pytest

from pig.computer import HoldAt, play_turn
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


@pytest.mark.parametrize("turn_total, expected", [(0, True), (19, True), (20, False), (25, False)])
def test_hold_at_20_rolls_below_limit_and_holds_at_or_above(game, turn_total, expected):
    strategy = HoldAt(20)

    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) == expected


def test_default_limit_is_20():
    strategy = HoldAt()

    assert strategy.limit == 20


def test_limit_can_be_choosen():
    strategy = HoldAt(10)

    assert strategy.limit == 10


@pytest.mark.parametrize("turn_total, expected", [(5, False), (4, True)])
def test_holds_when_winning_but_rolls_when_one_short(game, turn_total, expected):
    strategy = HoldAt(20)

    game.scores[game.player] = 95
    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) == expected


def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"


def test_end_turn_on_a_1_and_give_a_score_of_0(game, fake_die):
    game.die = fake_die(5, 1)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


def test_returns_the_values_it_rolled(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    rolls = play_turn(game, HoldAt(20))

    assert rolls == [6, 6, 6, 4]


def test_can_win_the_game(game, fake_die):
    game.scores["Ada"] = 95
    game.die = fake_die(6)

    play_turn(game, HoldAt(20))

    assert game.winner == "Ada"


def test_two_computer_players_play_a_whole_game_to_the_end():
    game = PigGame(["Ada", "Bo"])

    strategy_ada = HoldAt(20)
    strategy_bo = HoldAt(20)

    while not game.is_over():
        if game.player == "Ada":
            play_turn(game, strategy_ada)
        else:
            play_turn(game, strategy_bo)

    assert game.is_over()
    assert game.winner in ["Ada", "Bo"]
