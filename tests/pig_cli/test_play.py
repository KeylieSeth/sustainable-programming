"""Tests for pig_cli.play."""

from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold, play


def test_the_computer_holds_below_its_limit_when_holding_wins():
    assert not computer_wants_to_roll(95, 5)


def test_h_means_hold():
    assert is_hold("h")


def test_not_h_means_no_hold():
    assert not is_hold("r")


def test_nothing_means_no_hold():
    assert not is_hold("")


def test_uppercase_h_means_hold():
    assert is_hold("H")


def test_whitespace_around_h_means_hold():
    assert is_hold(" h ")


def test_computer_wants_to_roll_when_turn_total_is_zero():
    assert computer_wants_to_roll(0, 0)


def test_computer_does_not_want_to_roll_when_turn_total_is_twenty():
    assert not computer_wants_to_roll(0, 20)


def test_computer_wants_to_roll_when_turn_total_is_99():
    assert computer_wants_to_roll(99, 0)


def test_computer_wants_to_roll_when_score_is_19():
    assert computer_wants_to_roll(0, 19)


def test_computer_does_not_want_to_roll_when_goal_is_reached():
    assert not computer_wants_to_roll(100, 0)


def dice(*values):
    """A stand-in for the die that gives the values in order."""
    queue = list(values)
    return lambda: queue.pop(0)


def answers(*replies):
    """A stand-in for input that gives the replies, in order, whatever it is asked."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == [
        "You rolled a 4.",
        "You rolled a 5.",
        "You hold. Your score is 19.",
    ]


def test_a_one_loses_the_turn_total():
    said = []

    score = human_turn(10, roll=dice(4, 1), ask=answers("r", "r"), say=said.append)

    assert score == 10
    assert said == ["You rolled a 4.", "You rolled a 1 and lose your turn total."]


def test_computer_rolls_add_up_until_its_limit():
    said = []

    score = computer_turn(10, roll=dice(6, 6, 6, 6), pause=0, say=said.append)

    assert score == 34
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer holds. Its score is 34.",
    ]


def test_a_one_makes_the_computer_lose_its_turn_total():
    said = []

    score = computer_turn(10, roll=dice(6, 1), pause=0, say=said.append)

    assert score == 10
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 1 and loses its turn total.",
    ]


def test_computer_holds_when_it_can_reach_the_goal():
    said = []

    score = computer_turn(95, roll=dice(5), pause=0, say=said.append)

    assert score == 100
    assert said == ["The computer rolled a 5.", "The computer holds. Its score is 100."]


def test_the_player_can_win_the_game():
    said = []

    winner = play(
        roll=dice(*([6] * 17)), pause=0, say=said.append, ask=answers(*(["r"] * 17 + ["h"]))
    )

    assert winner == "you"
    assert "You win!" in said


def test_the_computer_can_win_the_game():
    said = []

    winner = play(roll=dice(*([6] * 17)), pause=0, say=said.append, ask=answers(*(["h"] * 5)))

    assert winner == "computer"
    assert "The computer wins." in said
