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
    buttons = [get_func(s[1:-1]) for s in data[0].split()]
    results = get_reachable({"0"}, buttons)
    print(sum([int(n) for n in results]))


def get_func(btn):
    if btn == "bksp":
        return lambda n: "0" if len(n) == 1 else n[:-1]
    elif btn == "oct":
        return lambda n: oct(int(n))[2:]
    elif len(btn) == 1:
        return lambda n: btn if n == "0" else n + btn
    elif btn[0] == "*":
        return lambda n: str(int(n) * int(btn[1:]))
    elif btn[0] == "/":
        return lambda n: str(int(n) // int(btn[1:]))
    elif "->" in btn:
        l, r = btn.split("->", 1)
        return lambda n: n.replace(l, r)


def get_reachable(states, buttons) -> set[str]:
    found_new = True
    while found_new:
        new_states = states.copy()
        found_new = False
        for state in states:
            for btn in buttons:
                new_state = btn(state)
                if new_state in states or len(new_state) > 4:
                    continue
                new_states.add(new_state)
                found_new = True
        states = new_states
    return states


if __name__ == "__main__":
    main()
