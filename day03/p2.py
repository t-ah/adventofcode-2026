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
    x_grid = defaultdict(list)
    y_grid = defaultdict(list)
    grid = {}
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] == "#":
                x_grid[x].append(y)
                y_grid[y].append(x)
                grid[x, y] = True
    squares = 0
    for x, ys in x_grid.items():
        for y_i in range(len(ys)):
            top_right = (x, ys[y_i])
            for other_x, other_ys in x_grid.items():
                if other_x >= x:
                    continue
                for y2 in other_ys:
                    if y2 < top_right[1]:
                        continue
                    top_left = (other_x, y2)
                    dx = abs(x - other_x)
                    dy = abs(top_right[1] - y2)
                    if (top_left[0] + dy, top_left[1] + dx) in grid and (
                        top_right[0] + dy,
                        top_right[1] + dx,
                    ) in grid:
                        squares += 1
    print(squares)


if __name__ == "__main__":
    main()
