from collections import Counter
from functools import reduce
from pathlib import Path


def main():
    for file_name in ["p2-test.txt", "p2-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(file_name)
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return [int(x) for x in s.strip().split("\n")]


def solve(data, _) -> None:
    counts = Counter(data)
    print(reduce(lambda x, y: x * y, (t[0] for t in counts.most_common()[-3:])))


if __name__ == "__main__":
    main()
