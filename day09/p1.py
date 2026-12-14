from collections import defaultdict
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
    return s.strip().split("\n")


def solve(data, _) -> None:
    grid = defaultdict(lambda: "#")
    relevant = set()

    for y, line in enumerate(data):
        for x, content in enumerate(line):
            grid[x, y] = content
            if content != ".":
                for nxy in neighbours(x, y):
                    if grid[nxy] == ".":
                        relevant.add(nxy)
            else:
                relevant.add(
                    (x, y)
                )  # why do I need to add all in the first round? which ones were missing before?
    for x, y in (
        (0, 0),
        (0, len(data) - 1),
        (len(data[0]) - 1, 0),
        (len(data[0]) - 1, len(data) - 1),
    ):
        if grid[x, y] == ".":
            relevant.add((x, y))
    while len(relevant) > 0:
        relevant = repair(relevant, grid)
    result = 0
    for x, y in grid:
        result += time_map[grid[x, y]] * (1 + 1000 * x + y)
    print(result)


time_map = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}


def neighbours(x, y):  # S N E W
    return ((x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y))


repair_map = {
    # S  N  E  W
    (1, 1, 0, 0): "|",
    (1, 0, 1, 0): "F",
    (1, 0, 0, 1): "7",
    (0, 1, 1, 0): "L",
    (0, 1, 0, 1): "J",
    (0, 0, 1, 1): "-",
}


def repair(relevant, grid) -> set[tuple[int, int]]:
    new_relevant = set()
    for x, y in relevant:
        surroundings = (
            south(x, y, grid),
            north(x, y, grid),
            east(x, y, grid),
            west(x, y, grid),
        )
        if surroundings in repair_map:
            grid[x, y] = repair_map[surroundings]
            for n in neighbours(x, y):
                if grid[n] == ".":
                    new_relevant.add(n)
        else:
            surroundings = (
                tuple(  # invert because we check blockers instead of connectors now
                    [
                        not blocked
                        for blocked in (
                            blocked_south(x, y, grid),
                            blocked_north(x, y, grid),
                            blocked_east(x, y, grid),
                            blocked_west(x, y, grid),
                        )
                    ]
                )
            )
            if surroundings in repair_map:
                grid[x, y] = repair_map[surroundings]  # pyright: ignore[reportArgumentType]
                for n in neighbours(x, y):
                    if grid[n] == ".":
                        new_relevant.add(n)
    return new_relevant


def blocked_south(x, y, grid):
    return grid[x, y + 1] in {"#", "F", "7", "-"}


def blocked_north(x, y, grid):
    return grid[x, y - 1] in {"#", "L", "J", "-"}


def blocked_east(x, y, grid):
    return grid[x + 1, y] in {"#", "F", "L", "|"}


def blocked_west(x, y, grid):
    return grid[x - 1, y] in {"#", "J", "7", "|"}


def south(x, y, grid):
    return grid[x, y + 1] in {"|", "J", "L"}


def north(x, y, grid):
    return grid[x, y - 1] in {"|", "F", "7"}


def east(x, y, grid):
    return grid[x + 1, y] in {"-", "J", "7"}


def west(x, y, grid):
    return grid[x - 1, y] in {"-", "F", "L"}


if __name__ == "__main__":
    main()
