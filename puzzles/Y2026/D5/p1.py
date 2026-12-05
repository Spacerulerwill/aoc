from typing import Any, Iterator
import re
from itertools import product


def calculate_result_from_buttons(buttons: list[str]) -> Iterator[int]:
    result = 0
    for button in buttons:
        if (match := re.match(r"\[([0-9]+)\]", button)) is not None:
            val = int(match.group(1))
            result = result * 10 + val
        elif (match := re.match(r"\[\*([0-9]+)\]", button)) is not None:
            val = int(match.group(1))
            result *= val
        elif (match := re.match(r"\[/([0-9]+)\]", button)) is not None:
            val = int(match.group(1))
            result //= val
        elif (match := re.match(r"\[([0-9]+)->([0-9]+)\]", button)) is not None:
            a = match.group(1)
            b = match.group(2)
            result = int(str(result).replace(a, b))
        elif button == "[oct]":
            result = int(oct(result)[2:])
        elif button == "[bksp]":
            result //= 10
        else:
            raise ValueError(f"Found invalid button: {button}")
        yield result


def puzzle(input: str) -> Any:
    buttons = input.split()
    numbers = set()

    for input in product(buttons, repeat=3):
        for result in calculate_result_from_buttons(input):
            numbers.add(result)

    return sum(numbers)


print(puzzle("[9] [*9] [/2] [1->9] [oct] [bksp]"))
