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
    pattern = ["r", "o", "y", "g", "b", "v"]
    distances = {}
    for i in range(len(pattern)):
        for j in range(1, 7):
            distances[pattern[i], pattern[(i + j) % 6]] = j
    position = "r"
    total_distance = 0
    for char in data[0]:
        total_distance += distances[position, char]
        position = char
    print(total_distance)


if __name__ == "__main__":
    main()
