import sys
from math import sqrt
from pathlib import Path


def main():
    for file_name, coords, target in [
        ("p2-test.txt", ((11, 20), (10, 22), (12, 20)), "7"),
        ("p2-input.txt", ((47, 30), (29, 59), (56, 35)), "2026"),
    ]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(f"\033[96m Solving for {file_name} ...\033[0m")
            solve(format_input(read_input(path)), file_name, coords, target)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n")


def solve(data, _, coords, target) -> None:
    grid = {}
    for line in data:
        l, r = line.split("-", 1)
        for to in r.split(","):
            if l not in grid:
                grid[l] = set()
            grid[l].add(to)
            if to not in grid:
                grid[to] = set()
            grid[to].add(l)
    corner_nodes = [n for n in grid if len(grid[n]) == 2]
    border_nodes = [n for n in grid if len(grid[n]) <= 3]  # I know we don't need this  # noqa: F841

    coordinates = {}
    origin = corner_nodes[0]
    coordinates[origin] = (0, 0)
    length = int(sqrt(len(grid)))

    # fix first row (y = 0)
    x = 1
    y = 0
    current = next(iter(grid[origin]))  # arbitrary neighbour
    coordinates[current] = (x, 0)
    while current not in corner_nodes:
        x += 1
        current = find_next_free_on_border(current, grid, coordinates)
        coordinates[current] = (x, 0)

    # fix the other nodes row by row
    line_start = origin
    while y + 1 < length:
        y += 1
        x = 0
        line_start = find_next_free_on_border(line_start, grid, coordinates)
        coordinates[line_start] = (0, y)
        current = line_start
        while x + 1 < length:
            x += 1
            current = find_next_free_inside(current, grid, coordinates)
            coordinates[current] = (x, y)

    # find the right transformation
    anchors = [coordinates[n] for n in ["1", "2", "3"]]
    target_coord = coordinates[target]
    anchors, target_coord = find_right_anchors(anchors, coords, target_coord, length)

    shift_x = coords[0][0] - anchors[0][0]
    shift_y = coords[0][1] - anchors[0][1]
    print(f"{target_coord[0] + shift_x},{target_coord[1] + shift_y}")


def find_right_anchors(anchors, coords, target_coord, length):
    for _ in range(2):
        for _ in range(4):
            if anchors_correct(anchors, coords):
                return anchors, target_coord
            else:
                anchors = [turned(xy, length - 1) for xy in anchors]
                target_coord = turned(target_coord, length - 1)
        anchors = [flipped(xy, length - 1) for xy in anchors]
        target_coord = flipped(target_coord, length - 1)
    print("Error, correct orientation not found.")
    sys.exit(-1)


def anchors_correct(anchors, expected):
    a1, a2, a3 = anchors
    e1, e2, e3 = expected
    if a1[0] - a2[0] != e1[0] - e2[0]:
        return False
    if a1[1] - a2[1] != e1[1] - e2[1]:
        return False
    if a2[0] - a3[0] != e2[0] - e3[0]:
        return False
    if a2[1] - a3[1] != e2[1] - e3[1]:  # noqa: SIM103
        return False
    return True


def turned(xy: tuple[int, int], max_x: int) -> tuple[int, int]:
    return max_x - xy[1], xy[0]


# the description speaks about flipping, but it does not seem to be necessary in any input
def flipped(xy: tuple[int, int], max_x: int) -> tuple[int, int]:
    return max_x - xy[0], xy[1]


# find a border node that has not been fixed
def find_next_free_on_border(current, grid, coordinates):
    candidates = grid[current]
    for c in candidates:
        if c not in coordinates and len(grid[c]) <= 3:
            return c
    print("Error, no candidate node.")
    sys.exit(-1)


# find a node that has two fixed neighbours
def find_next_free_inside(current, grid, coordinates):
    candidates = [n for n in grid[current] if n not in coordinates]
    for c in candidates:
        fixed_neighbours = [n for n in grid[c] if n in coordinates]
        if len(fixed_neighbours) == 2:
            return c
    print("Error, no candidate node.")
    sys.exit(-1)


if __name__ == "__main__":
    main()
