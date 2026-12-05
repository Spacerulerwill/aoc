from typing import Any
import re
import sys

sys.setrecursionlimit(100000000)


def apply_button_op(num: int, button: str) -> int:
    result = num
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
    if result > 9999:
        return num
    return result


def puzzle(input: str) -> Any:
    buttons = input.split()
    seen = set()

    def dfs(num: int = 0):
        if num in seen:
            return
        seen.add(num)
        for button in buttons:
            new_val = apply_button_op(num, button)
            if new_val != num:
                dfs(new_val)

    dfs(0)
    return sum(seen)
