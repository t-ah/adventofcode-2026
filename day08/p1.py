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
    seed = data[0][6:]
    start = int(data[1][16:]) - 1
    length = int(data[2][17:])

    n = 0
    while len(seed) < start + length:
        seed += seed[n : n + n + 1][::-1]
        n += 1
    print(seed[start : start + length])


if __name__ == "__main__":
    main()
