"""
Finally!
It's over!
Needed a nudge to look at the edges. Then a few more off-by-1s as is tradtition.
Still a lot that could be optimized..
"""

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
    return s.strip()


class Room:
    def __init__(self, raw):
        parts = raw.split("\n\n", 2)
        self.name = parts[0][6]
        self.recursive = parts[1].split("\n")
        self.mundane = parts[2].split("\n")


def solve(data, _) -> None:
    rooms_list = [Room(raw) for raw in data.split("\n\n\n")]
    rooms = {room.name: room for room in rooms_list}
    cache = {}
    result = resolve("T", 9, rooms, cache)
    print(result["east", "west"] - 1)


def resolve(room, depth, rooms, cache):
    if (room, depth) in cache:
        return cache[room, depth]
    if depth == 0:
        layout = rooms[room].mundane
        grid = defaultdict(lambda: "#")
        for y, line in enumerate(layout):
            for x, cell in enumerate(line):
                grid[x, y] = cell
        # costs and graph separate because I don't want to think about nested structures right now
        costs = {}
        graph = defaultdict(list)
        for x, y in list(grid.keys()):
            if grid[x, y] == ".":
                for nx, ny in neighbours(x, y):
                    if grid[nx, ny] == ".":
                        costs[(x, y), (nx, ny)] = 1
                        graph[x, y].append((nx, ny))
        center = len(layout) // 2
        distances = {}
        coordinates = {
            "north": (center, 0),
            "south": (
                center,
                len(layout) - 1,
            ),
            "east": (len(layout) - 1, center),
            "west": (0, center),
        }
        for center_name, center_xy in coordinates.items():
            center_distances = dijkstra(center_xy, graph, costs)
            for other_center_name, other_center_xy in coordinates.items():
                if other_center_name == center_name:
                    continue
                if other_center_xy in center_distances:
                    distances[center_name, other_center_name] = (
                        center_distances[other_center_xy] + 1
                    )
                    distances[other_center_name, center_name] = (
                        center_distances[other_center_xy] + 1
                    )
        cache[room, depth] = distances
        return distances
    else:
        costs = {}
        graph = defaultdict(set)  # technically this is the same graph each time
        layout = rooms[room].recursive
        for y, line in enumerate(layout):
            for x, cell in enumerate(line):
                cell_distances = resolve(cell, depth - 1, rooms, cache)
                directions = ("north", "south", "east", "west")
                for d1 in directions:
                    for d2 in directions:
                        if d1 == d2:
                            continue
                        distance = (
                            cell_distances[d1, d2]
                            if (d1, d2) in cell_distances
                            else float("inf")
                        )
                        node1 = moved(x, y, d1)
                        node2 = moved(x, y, d2)
                        costs[node1, node2] = distance
                        costs[node2, node1] = distance
                        graph[node1].add(node2)
                        graph[node2].add(node1)
        center = len(layout) // 2
        distances = {}
        coordinates = {
            "north": (center, 0, "h"),
            "south": (center, len(layout), "h"),
            "east": (len(layout), center, "v"),
            "west": (0, center, "v"),
        }
        for center_name, center_xy in coordinates.items():
            center_distances = dijkstra(center_xy, graph, costs)
            for other_center_name, other_center_xy in coordinates.items():
                if other_center_name == center_name:
                    continue
                if other_center_xy in center_distances:
                    distances[center_name, other_center_name] = center_distances[
                        other_center_xy
                    ]
                    distances[other_center_name, center_name] = center_distances[
                        other_center_xy
                    ]
        cache[room, depth] = distances
        return distances


def moved(x, y, d):
    match d:
        case "north":
            return x, y, "h"
        case "south":
            return x, y + 1, "h"
        case "east":
            return x + 1, y, "v"
        case "west":
            return x, y, "v"


def dijkstra(start, graph, costs):
    distance = {}
    q = set()
    for node in graph:
        distance[node] = float("inf")
        q.add(node)
    distance[start] = 0
    while len(q) > 0:
        node = min(q, key=lambda n: distance[n])
        q.remove(node)
        for nb in graph[node]:
            if nb in q:
                update_distance(node, nb, distance, costs)
    return distance


def update_distance(node, nb, distance, costs):
    alt = distance[node] + costs[node, nb]
    distance[nb] = min(distance[nb], alt)


def neighbours(x, y):
    return ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))


if __name__ == "__main__":
    main()
