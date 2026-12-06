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
    corner_nodes = [n for n in grid if len(grid[n]) == 2]  # I know we don't need this
    border_nodes = [n for n in grid if len(grid[n]) <= 3]
    node_distances = {n: distance_to_border(n, grid, border_nodes) for n in grid}
    sorted_by_dist = sorted(node_distances.items(), key=lambda it: it[1])
    print(sorted_by_dist[-1])


# simple flooding
def distance_to_border(node, grid, border_nodes) -> int:
    if node in border_nodes:
        return 0
    visited_nodes = {node}
    last_added_nodes = {node}
    distance = 0
    while True:
        new_nodes = set()
        distance += 1
        # print(distance)
        for n in last_added_nodes:
            for neighbour in grid[n]:
                if neighbour in border_nodes:
                    # print(neighbour, distance)
                    return distance
                if neighbour not in visited_nodes:
                    new_nodes.add(neighbour)
                    visited_nodes.add(neighbour)
            if len(new_nodes) == 0:
                return -1
            last_added_nodes = new_nodes


if __name__ == "__main__":
    main()
