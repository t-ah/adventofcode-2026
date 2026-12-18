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
    acc = 2026
    for line in data:
        instr = line.split(" ")
        if len(instr) > 5:
            thresh = int(instr[-1])
            if instr[-2] == ">" and acc <= thresh:
                continue
            if instr[-2] == "<" and acc >= thresh:
                continue
        if instr[2][0] == "a":
            acc += int(instr[4])
        else:
            acc = int(instr[2]) - acc
    print(acc)


if __name__ == "__main__":
    main()
