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
    x_grid = defaultdict(list)
    y_grid = defaultdict(list)
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] == "#":
                x_grid[x].append(y)
                y_grid[y].append(x)
    squares = 0
    for x, ys in x_grid.items():
        for y_i in range(len(ys)):
            top_left = (x, ys[y_i])
            for y_j in range(y_i + 1, len(ys)):
                bottom_left = (x, ys[y_j])
                length = ys[y_j] - ys[y_i]
                if x + length in y_grid[ys[y_i]] and x + length in y_grid[ys[y_j]]:
                    squares += 1
    print(squares)


def count_rectangles(x_grid, y_grid):
    rectangles = 0
    for x, ys in x_grid.items():
        for y_i in range(len(ys)):
            top_left = (x, ys[y_i])
            for y_j in range(y_i + 1, len(ys)):
                bottom_left = (x, ys[y_j])
                for other_x in y_grid[bottom_left[1]]:
                    if other_x <= bottom_left[0]:
                        continue
                    bottom_right = (other_x, bottom_left[1])
                    top_right = (other_x, top_left[1])
                    if other_x in y_grid[top_left[1]]:
                        rectangles += 1
    return rectangles


if __name__ == "__main__":
    main()
