# The dice example

## What it does
The program creates 5 dice that are to be thrown once and calculates the sum of the dice values.

- `Die`: Creates a dice and has a method to roll it, returning a value between 1 and 6.
- `Hand`: Represents a collection of dice and creates five dice by default.

The program starts in [`__main__.py`](src/dice/__main__.py), while the classes are defined in [`dice.py`](src/dice/dice.py).

## The code
```python
def __init__(self, sides: int = 6, rng: random Random | None = None) -> None:
        if sides < 2:
            raise ValueError(f"a die needs at least 2 sides, got {sides}")
        self.sides = sides
        self._rng = rng or random.Random()
        self.value: int | None = None 
``` 

When a dice is created it initially gets 6 sides by default, it gets a random number generator, its initial value is set to None and it checks that the dice has at least two sides.

The reason for passing the random number generator into the method through dependency injection is to make it possible to create specific scenarios during testing and compare the expected result with the actual result.

## Measurements
| Method | Cyclomatic complexity | Cognitive complexity |
|:---|---:|---:|
| `Die.__init__` | 3 | 2 |
| `Die.roll` | 1 | 0 |
| `Hand.__init__` | 3 | 1 |
| `Hand.roll` | 2 | 0 | 
| `Hand.total` | 3 | 1 |

Command used: `uv run poe metrics`

Low complexity scores generally indicate that the code has simple logic that is easy to understand.

## Test coverage
![Coverage report for dice.py](img/coverage.png)

*Figure 1: Test coverage for the dice example.*

The coverage report shows that all lines of code in dice.py were executed during testing. There are no red lines indicating code that was not covered by the tests.

## Diagrams
### UML
```mermaid
classDiagram
    class Die {
        + int sides
        - Random _rng
        + int value
        + __init__(sides, rng)
        + roll() int
    }

    class Hand {
        + List~Die~ dice
        + __init__(count, rng)
        + roll() List~int~
        + total() int
    }

    Hand "1" *-- "0..*" Die 
```

*The composition relationship indicates that one Hand contains zero or more Die objects.*

### Flowchart
```mermaid
flowchart TD
    START([Start]) --> MAIN[main] --> CREATEHAND[CreateHand] --> ROLL[Roll] --> PRINT[/Print values and total/] --> END([End])

```