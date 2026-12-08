"""Tests for pig_cli.play."""

from pig_cli.play import computer_wants_to_roll, is_hold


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


def test_computer_wants_to_roll_when_score_is_99():
    assert computer_wants_to_roll(99, 0)


def test_computer_wants_to_roll_when_score_is_19():
    assert computer_wants_to_roll(0, 19)


def test_computer_does_not_want_to_roll_when_goal_is_reached():
    assert not computer_wants_to_roll(100, 0)
