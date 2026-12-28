def parse(input):
    seed = input[0].split(": ")[1]
    start = int(input[1].split(": ")[1])
    length = int(input[2].split(": ")[1])
    return seed, start, length


def find_pass(seed, start, length):
    for i in range(start + length):
        for j in range(2 * i, i - 1, -1):
            seed += seed[j]
        if len(seed) > start + length:
            return seed[start - 1 : start - 1 + length]


def lenght_of_step(seed, n):
    return len(seed) + n * (n + 1) // 2


def stop(seed, l):
    # solution of lenght_of_step > l+len(seed)
    return int(-1 / 2 + (2 * l - 2 * len(seed) + 1 / 4) ** 0.5) + 1


def find_pass2(seed, start, length):
    stop_step = stop(seed, start + length)
    start_tail = start - lenght_of_step(seed, stop_step - 1) + 1

    for i in range(start + length):
        for j in range(2 * i, i - 1, -1):
            seed += seed[j]
        if len(seed) > 2 * stop_step + 3:
            break

    seed_tail = ""
    for i in range(stop_step, stop_step + 2):
        for j in range(2 * i, i - 1, -1):
            seed_tail += seed[j]
    return seed_tail[start_tail : start_tail + length]


def part1(input):
    return find_pass2(*parse(input))


def part2(input):
    seed, start, length = parse(input)
    return find_pass2(seed, start + 100_000_000_000_000, length)


if __name__ == "__main__":
    from utils import get_input

    test_input = [
        "Seed: abcde",
        "Password start: 60",
        "Password length: 8",
    ]
    real_input = get_input("https://adventofcode.com/2026/day/8/input")

    print("=== Part 1 ===")
    print(f"Test: {part1(test_input)}")
    print(f"Solution: {part1(real_input)}")
    print("=== Part 2 ===")
    print(f"Test: {part2(test_input)}")
    print(f"Solution: {part2(real_input)}")
