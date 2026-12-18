from collections import defaultdict
from math import prod
from pathlib import Path


def main():
    for file_name in ["p1-test.txt", "p1-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(f"\033[96m Solving for {file_name} ...\033[0m")
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n\n")


def solve(regions, _) -> None:
    print(prod([min_distances(region.split("\n")) for region in regions]))


def min_distances(region) -> int:
    grid = defaultdict(lambda: "#")
    starts = []
    for y, line in enumerate(region):
        for x, cell in enumerate(line):
            grid[x, y] = cell
            if cell == "@":
                starts.append((x, y))
    return sum([min_distance(grid, start) for start in starts])


def min_distance(grid, start) -> int:
    current = {start}
    seen = {start}
    steps = 0
    while len(current) > 0:
        steps += 1
        next = set()
        for pos in current:
            for n_pos in neighbours(*pos):
                if n_pos in seen:
                    continue
                if grid[n_pos] == "S":
                    return steps
                if grid[n_pos] == ".":
                    next.add(n_pos)
                    seen.add(n_pos)
        current = next
    raise Exception("No path from @ to S.")  # noqa: TRY002


def neighbours(x, y):
    return ((x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y))


if __name__ == "__main__":
    main()
