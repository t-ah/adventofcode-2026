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
    result = 0
    for code in data:
        for length in range(1, len(code) + 1):
            if test_length(length, code):
                result += length
                break
    print(result)


def test_length(length, code):
    for start_index in range(length):
        index = start_index
        current = code[start_index]
        while index < len(code):
            if code[index] == "?":
                pass
            elif current == "?":
                current = code[index]
            elif code[index] == current:
                pass
            else:
                return False
            index += length
    return True


if __name__ == "__main__":
    main()
