from collections import Counter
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
    pattern = ["o", "y", "g", "b", "v"]
    counts = Counter(data[0])
    total_distance = 6 * counts["r"]
    skips = 1
    for next in reversed(pattern):
        if next in counts:
            total_distance += 6 - skips + (counts[next] - 1) * 6
            skips = 1
        else:
            skips += 1
    print(total_distance)


if __name__ == "__main__":
    main()
