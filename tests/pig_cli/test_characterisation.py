"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 9, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_a_1_loses_the_turn_total_for_computer_and_player(run):
    output = run(["r"], [1, 1])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 1 and lose your turn total.\n"
        "The computer rolled a 1 and loses its turn total.\n"
        "You have 0, the computer 0.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize(
    "answer, expected", [("r", False), ("", False), ("H", True), ("h", True), ("x", False)]
)
def test_input_that_is_empty_or_not_r_or_h(run, answer, expected):
    output = run([answer], [4, 3, 4, 5, 6])

    assert ("You hold." in output) == expected


def test_win_by_rolling_17_sixes_and_hold_then_no_more_games(run):
    answers = ["r"] * 17 + ["h", "n"]
    dice = [6] * 17

    output = run(answers, dice)

    assert "You win!" in output
    assert output.endswith("Play again? [y/n] Bye!\n")


def test_computer_wins_play_again(run):
    answers = ["h"] * 5 + ["y"]
    computer_dice = [6] * 17

    output = run(answers, computer_dice)

    assert "The computer wins" in output
    assert output.count("Pig: the first to 100 wins.") == 2


@pytest.mark.parametrize(
    "answer, expected",
    [("y", True), ("Y", False), ("r", False), ("", False), ("H", False), ("h", False)],
)
def test_what_answers_to_play_again_or_quit(run, answer, expected):
    answers = ["r"] * 17 + ["h", answer]
    dice = [6] * 17

    output = run(answers, dice)

    assert output.count("Pig: the first to 100 wins.") == (2 if expected else 1)
