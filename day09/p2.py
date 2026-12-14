# mom's best spaghetti
# Acknowledgments: https://www.reddit.com/r/adventofcode/s/jTuQV2fZjz
# TODO: cleanup this mess
from collections import defaultdict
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
        relevant = [xy for xy, content in grid.items() if content == "."]
    result = 0
    for x, y in grid:
        result += time_map[grid[x, y]] * (1 + 1000 * x + y)
    print(result)


def print_grid(data, grid):
    for y in range(len(data)):
        line = ""
        for x in range(len(data[0])):
            line += grid[x, y]
        print(line)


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
        adjacent_connections = (
            south(x, y, grid),
            north(x, y, grid),
            east(x, y, grid),
            west(x, y, grid),
        )
        if adjacent_connections in repair_map:
            grid[x, y] = repair_map[adjacent_connections]
            for n in neighbours(x, y):
                if grid[n] == ".":
                    new_relevant.add(n)
        else:
            adjacent_blocks = (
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
            if adjacent_blocks in repair_map:
                grid[x, y] = repair_map[adjacent_blocks]  # pyright: ignore[reportArgumentType]
                for n in neighbours(x, y):
                    if grid[n] == ".":
                        new_relevant.add(n)
            else:  # new rule: check specific case that the input allows
                if sum(adjacent_connections) == 1:  # only 1 adjacent connection
                    if sum(adjacent_blocks) == 3:  # i.e. 1 block, leaving 2 open (".")
                        options = [n for n in neighbours(x, y) if grid[n] == "."]
                        dir = conn_to_dir[adjacent_connections]
                        current, dir = moved((x, y), dir)
                        while grid[current] != "." and current != (x, y):
                            current, dir = follow(grid, current, dir)
                        if current == (x, y):
                            continue
                        # now check if we came out adjacent to our original position, then that is out
                        if current in options:
                            options.remove(current)
                            target = options[0]
                            # how to get from the 1 connection to the 1 target option left
                            vec = list(adjacent_connections)
                            dx, dy = target[0] - x, target[1] - y
                            vec[offset_to_dir_index[dx, dy]] = True
                            piece = repair_map[tuple(vec)]  # pyright: ignore[reportArgumentType]
                            grid[x, y] = piece
                            for n in neighbours(x, y):
                                if grid[n] == ".":
                                    new_relevant.add(n)
    return new_relevant


conn_to_dir = {
    (1, 0, 0, 0): "S",
    (0, 1, 0, 0): "N",
    (0, 0, 1, 0): "E",
    (0, 0, 0, 1): "W",
}

follow_dir = {
    "E": {
        "-": "W",
        "L": "N",
        "F": "S",
    },
    "W": {
        "-": "E",
        "7": "S",
        "J": "N",
    },
    "N": {
        "|": "S",
        "J": "W",
        "L": "E",
    },
    "S": {
        "|": "N",
        "F": "E",
        "7": "W",
    },
}


def follow(grid, pos, src_dir):
    content = grid[pos]
    target_dir = follow_dir[src_dir][content]
    return moved(pos, target_dir)


move_mod = {
    "N": (0, -1),
    "S": (0, +1),
    "E": (+1, 0),
    "W": (-1, 0),
}

offset_to_dir_index = {
    (0, +1): 0,
    (0, -1): 1,
    (+1, 0): 2,
    (-1, 0): 3,
}

opposite_dir = {
    "N": "S",
    "S": "N",
    "E": "W",
    "W": "E",
}


def moved(pos, dir):
    mod = move_mod[dir]
    return (pos[0] + mod[0], pos[1] + mod[1]), opposite_dir[dir]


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
