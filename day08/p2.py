"""
Interesting day. First it looks impossible, then you get an idea and then you only fix 7, no, 8 off-by-1s.
"""

from pathlib import Path


def main():
    for file_name in ["p2-test.txt", "p2-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(f"\033[96m Solving for {file_name} ...\033[0m")
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n")


def solve(data, _) -> None:
    seed = data[0][6:]
    start = int(data[1][16:]) - 1
    length = int(data[2][17:])

    start += 100000000000000

    result = ""
    for position in range(start, start + length):
        result += determine(seed, position)
        print(result)


def determine(seed, position) -> str:
    if position < len(seed):
        return seed[position]
    n = 0
    seed_len = len(seed)
    # first find out for which N we have received the position
    while seed_len <= position:
        n += 1
        seed_len += n
    # position must be within n steps from the end
    end_offset = (seed_len - 1) - position
    # the index from the end equals the index in the part that was reversed
    return determine(seed, n - 1 + end_offset)


if __name__ == "__main__":
    main()
