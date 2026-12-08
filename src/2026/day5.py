import re

MAX_FIGURES = 4


def _applies_button(current_value, button):
    if match := re.match(r"\[(\d)\]", button):
        return (
            current_value + match.group(1) if current_value != "0" else match.group(1)
        )
    if match := re.match(r"\[\*(\d)\]", button):
        return str(int(current_value) * int(match.group(1)))
    if match := re.match(r"\[\/(\d)\]", button):
        return str(int(current_value) // int(match.group(1)))
    if match := re.match(r"\[(\d)->(\d)\]", button):
        return current_value.replace(match.group(1), match.group(2))
    if button == "[oct]":
        return oct(int(current_value))[2:]
    if button == "[bksp]":
        return current_value[:-1] or "0"
    raise Exception(f"Wrong button {button}")


def _safe_applies_button(current_value, button):
    result = _applies_button(current_value, button)
    if len(result) > MAX_FIGURES:
        return current_value
    return result


def part1(input):
    buttons = input[0].split(" ")
    values = {"0"}
    for i in range(3):
        new_values = set()
        for button in buttons:
            for value in values:
                new_values.add(_applies_button(value, button))
        values |= new_values
    return sum(int(value) for value in values)


def part2(input):
    buttons = input[0].split(" ")
    values = {"0"}
    last_new_values = {"0"}
    while last_new_values:
        very_new_values = set()
        for button in buttons:
            for value in last_new_values:
                new_value = _safe_applies_button(value, button)
                if new_value not in values:
                    very_new_values.add(new_value)
        values |= very_new_values
        last_new_values = very_new_values
    return sum(int(value) for value in values)


if __name__ == "__main__":
    from utils import get_input

    test_input = ["[9] [*9] [/2] [1->9] [oct] [bksp]"]
    real_input = get_input("https://adventofcode.com/2026/day/5/input")

    print("=== Part 1 ===")
    print(f"Test: {part1(test_input)}")
    print(f"Solution: {part1(real_input)}")
    print("=== Part 2 ===")
    print(f"Test: {part2(test_input)}")
    print(f"Solution: {part2(real_input)}")
