def _get_instruction(barcode, lenght):
    instruction = ["?"] * lenght
    for i in range(len(barcode)):
        if barcode[i] not in (instruction[i % lenght], "?"):
            if instruction[i % lenght] == "?":
                instruction[i % lenght] = barcode[i]
            else:
                return None
    return "".join(instruction)


def _find_best_instruction(barcode):
    for lenght in range(1, len(barcode) + 1):
        instruction = _get_instruction(barcode, lenght)
        if instruction is not None:
            return instruction


def part1(barcodes):
    total = 0
    for barcode in barcodes:
        total += len(_find_best_instruction(barcode))
    return total


def part2(barcodes):
    return len(_find_best_instruction("".join(barcodes)))


if __name__ == "__main__":
    from utils import get_input

    test_input = [
        "rgbrgbrgbr",
        "?rv",
        "o??v???y",
        "??bg?v??",
        "??b?????",
        "???",
    ]
    real_input = get_input("https://adventofcode.com/2026/day/4/input")
    print("=== Part 1 ===")
    print(f"Test: {part1(test_input)}")
    print(f"Solution: {part1(real_input)}")
    print("=== Part 2 ===")
    print(f"Test: {part2(test_input)}")
    print(f"Solution: {part2(real_input)}")
