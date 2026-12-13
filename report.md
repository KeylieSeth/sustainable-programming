# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** Keylie Seth
- **Email:** keylie.seth@telia.com
- **Education program:** *Software Development*
- **Group in Assignment 2:** *the group, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->

Well structured code with describing method and variable names make the code easier to read. The code should be well documented so that a person could gain understanding of it without having to run the code themselves.

Every method should have atleast one corresponding test. The methods should be small and avoid taking to much responsibility, since few responsibilities are easier to implement tests for. The tests makes it easier to find faults in the code when it is executed or changed.

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did
- Using uv and poe to run project commands.
- Working with ruff for code quality and formatting.
- Running tests and checking test coverage with pytest.
- Writing documentation using Markdown.
- Creating class diagrams and flowcharts using Mermaid.

### An open question
Why would we use metric tools to measure code complexity when developers could review their own code, make adjustments and use comments to improve readability instead?

### What I think now
I understand now that clean code is not only about making code readable, but also about keeping it simple and structured while avoiding unnecessary complexity. Metrics such as cyclomatic complexity and cognitive complexity can help identify methods that might be difficult to understand or maintain.

Using metrics provides an indications of which parts of code might need to be simplified or rewritten, which can save time when reviewing larger codebases. I would also argue that metrics provide a more standardized way of evaluating code, reducing the influence of individual developer's subjective opinions about what makes code good or understandable. Using metrics as a complement to the developer's own code reviews can encourage developers to work towards common standards and conventions, making code more consistent and potentially easier for other developers to understand.

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did
- Created a [test_game.py](../clean-code/tests/pig/test_game.py) file with tests for the pig game using arrange-act-assert, fixtures and parametrization
- Used coverage to make sure that all lines and branches in the Pig game were tested, achieving 100% coverage.
- Found a bug even though the coverage report showed 100%. 
- Fixed the bug by writing a new test [test_a_score_exactly_at_the_goal_wins](../clean-code/tests/pig/test_game.py) and changing the comparison operator in the [hold() function](../clean-code/src/pig/game.py) from > to >= so that the new test passed.

### An open question
Why did the tests show 100% coverage when there was still a bug in the system?

### What I think now
Each test checks a specific behaviour of the original code. I would say that finding potential bugs requires testing different possible outcomes and edge cases. Coverage only tells us whether a line of code or a branch has been executed. It does not tell us whether the code behaves correctly. A test can only verify that the actual behaviour matches the expected behaviour defined in that specific test. Therefore, we need to look at the code from different angles and consider situations that might reveal unexpected behaviour.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did
- Created a [FakeDie class](../clean-code/tests/pig/conftest.py) as a fixture for the tests to use
- Created tests and skeleton implementations for HoldAt and play_turn in [/src/pig/computer.py](../clean-code/src/pig/computer.py)
- Wrote tests first, marked them as XFAIL when expected to fail, and committed them as RED
- Implemented the code needed to make the tests pass and committed the changes as GREEN
- Refactored the tests using parametrization (for example commit [`db39908`](https://github.com/KeylieSeth/sustainable-programming/commit/db39908))
- Added type hints and docstrings to computer.py in commit [`ff316c8`](https://github.com/KeylieSeth/sustainable-programming/commit/ff316c8)

### An open question
Is it a good idea to write tests for every possible scenario, or should testing be limited to realistic and likely scenarios?

### What I think now
I think TDD is useful because it encourages you to think about what can go wrong before implementing the code, potentially preventing bugs from being overlooked.

Compared to Exercise 4, I did not notice any bugs in the final implementation of Exercise 5, while a bug was discovered during Exercise 4.

TDD can feel slower because you spend time thinking about potential problems and writing tests before implementing the functionality. When writing the code first, you can implement the functionality and then use tests to identify problems. With TDD, you need to consider potential problems beforehand, including scenarios that might not occur during normal execution.

I also think that testing every possible scenario is not always necessary. It is important to focus on realistic scenarios, edge cases and situations where something could go wrong. I would say that it is important to find a balance between sufficient test coverage and spending too much time on unlikely scenarios when working with test driven development.

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did
- Used monkeypatch and capsys to observe original behaviour in [/tests/pig_cli/test_characterisation.py](../clean-code/tests/pig_cli/test_characterisation.py)
- Wrote characterisation tests before refactoring in commit [`b7f3ae2`](https://github.com/KeylieSeth/sustainable-programming/commit/b7f3ae2)
- Extracted decisions into their own functions ([`e989b5e`](https://github.com/KeylieSeth/sustainable-programming/commit/e989b5e)) and removed the global scores ([`b85328f`](https://github.com/KeylieSeth/sustainable-programming/commit/b85328f))
- Used dependency injection to pass roll, ask and say into `human_turn()`, `computer_turn()` and `play()` in [/src/pig_cli/play.py](../clean-code/src/pig_cli/play.py)
- Tested the decisions and turns using stand-ins, without monkeypatch or capsys in [/tests/pig_cli/test_play.py](../clean-code/tests/pig_cli/test_play.py)

### An open question
If unit tests cover the individual functions and their logic, what is the purpose of keeping characterisation tests after refactoring?

### What I think now
Code that was not written to be tested can be hard to test because it often contains hardcoded dependencies, such as input(), print() and random values, that cannot easily be changed to satisfy different testing scenarios.

Characterisation tests are useful for testing the program as a whole and documenting its existing behaviour, while unit tests focus on testing individual functions to make sure they behave as intended.

This exercise gave me insight into how different testing methods and techniques can be combined to improve the testability of code. For example, characterisation tests can first be used to capture the program's existing behaviour. Then seams and dependency injection can be introduced to make dependencies easier to control. Finally, the unit tests can be used to test individual functions in an isolated environment.

One could argue that characterisation tests are unnecessary when unit tests cover each of the individual functions. I would disagree, since characterisation tests can observe how different parts of the program work together, thereby providing a broader perspective and helping protect the overall behaviour of the program. This is useful during refactoring, since they help detect unintended changes in behaviour. Both types of tests therefore serve different but complementary purposes.

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did
- Identified code smells in [receipt.py](../clean-code/src/pizzeria/receipt.py) based on Kent Beck and Martin Fowler's *Refactoring: Improving the Design of Existing Code (1999)*
- Applied appropriate refactoring techniques to remove each smell, for example:
    - Renamed variables to prevent mysterious names in [`a22db00`](https://github.com/KeylieSeth/sustainable-programming/commit/a22db00)
    - Replaced magic literals with named constants to avoid using magic numbers, in commits [`8eeae75`](https://github.com/KeylieSeth/sustainable-programming/commit/8eeae75) - [`1497707`](https://github.com/KeylieSeth/sustainable-programming/commit/1497707)
    - Replaced Conditional statements with a Lookup Table in [`88a682d`](https://github.com/KeylieSeth/sustainable-programming/commit/88a682d)
    - Broke down the long `receipt()` function by extracting calculations into separate functions, each with a clearer responsibility (for example [`7862240`](https://github.com/KeylieSeth/sustainable-programming/commit/7862240))

### An open question
If we already have established principles and techniques for writing clean code, why don't we apply them from the beginning instead of having to go back and refactor our code later?

### What I think now
A lot of programming involves subjective decisions, and there is not always one correct way to solve a problem. Refactoring provides general guidelines for making code more understandable and readable. By identifying predefined code smells and applying appropriate refactoring techniques, we get a structured approach to improving code quality and making code easier to maintain.

One could ask why refactoring exists in the first place and why we do not simply write good code from the beginning. I would argue that many of the techniques used to write clean code come with experience. Factors such as time pressure and our understanding of the problem also influence our ability to write clean code from the start.

It is unrealistic to expect perfectly structured code from the beginning. Instead, refactoring provides us with tools to continuously improve our code in a structured way by identifying imperfections and applying techniques to reduce them.

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
