# TIL: a good heuristic is quite important
# TODO: worked, but slow
from collections import defaultdict
from math import prod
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
    return s.strip().split("\n\n")


def solve(regions, _) -> None:
    distances = []
    for region in regions:
        region = region.split("\n")
        grid = defaultdict(lambda: "#")
        starts = []
        for y, line in enumerate(region):
            for x, cell in enumerate(line):
                grid[x, y] = cell
                if cell == "@":
                    starts.append((x, y))
                    grid[x, y] = "."
        goal_state = [find_goal(grid, start) for start in starts]
        distances.append(a_star(grid, tuple(starts), tuple(goal_state)))
    print(prod(distances))


def a_star(grid, start_state, goal_state):
    open_list = {start_state}
    f = {start_state: 0}
    closed_list = set()
    preds = {}
    g = {start_state: 0}
    while len(open_list) > 0:
        current = min(open_list, key=lambda node: f[node])
        open_list.remove(current)
        if current == goal_state:
            return pred_distance(goal_state, start_state, preds)
        closed_list.add(current)
        expand(grid, current, open_list, closed_list, f, g, preds, goal_state)
    return False


def expand(grid, current, open_list, closed_list, f, g, preds, goal_state):
    for neighbour in multi_dim_neighbours(grid, current):
        if neighbour in closed_list:
            continue
        tentative_g = g[current] + 1
        if neighbour in open_list and tentative_g >= g[neighbour]:
            continue
        preds[neighbour] = current
        g[neighbour] = tentative_g
        f[neighbour] = tentative_g + heuristic(neighbour, goal_state, grid)
        open_list.add(neighbour)


def pred_distance(goal_state, start_state, preds):
    current = goal_state
    steps = 0
    while current != start_state:
        current = preds[current]
        steps += 1
    print(steps)
    return steps


def find_goal(grid, start) -> tuple[int, int]:
    current = {start}
    seen = {start}
    while len(current) > 0:
        next = set()
        for pos in current:
            for n_pos in neighbours(*pos):
                if n_pos in seen:
                    continue
                if grid[n_pos] == "S":
                    return n_pos
                if grid[n_pos] == ".":
                    next.add(n_pos)
                    seen.add(n_pos)
        current = next
    raise Exception("No path from @ to S.")  # noqa: TRY002


def multi_dim_neighbours(grid, state):
    result = []
    for offset in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        new_state = []
        for pos in state:
            new_pos = pos[0] + offset[0], pos[1] + offset[1]
            if grid[new_pos] != "#":
                new_state.append(new_pos)
            else:
                new_state.append(pos)
        result.append(tuple(new_state))
    return result


def heuristic(state, goal_state, grid) -> int:
    return max([distance(state[i], goal_state[i], grid) for i in range(len(state))])


def neighbours(x, y):
    return ((x, y + 1), (x, y - 1), (x + 1, y), (x - 1, y))


# @cache
def distance(pos1, pos2, grid) -> int:
    if grid[pos1] == "S":
        return 0
    current = {pos1}
    seen = {pos1}
    steps = 0
    while len(current) > 0:
        next = set()
        steps += 1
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


if __name__ == "__main__":
    main()
