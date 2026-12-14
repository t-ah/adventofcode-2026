# I know
# TODO: gaussian elimination might be interesting
from pathlib import Path

from z3 import Real, Solver


def main():
    for file_name in ["p2-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(f"\033[96m Solving for {file_name} ...\033[0m")
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n")


def add_variables(loc, variables):
    x, y = f"{loc}x", f"{loc}y"
    if x not in variables:
        variables[x] = Real(x)
        variables[y] = Real(y)


def solve(data, _) -> None:
    vars: dict[str, str] = {}
    s = Solver()
    for line in data:
        loc, instruction = line.split(" is ", 1)
        add_variables(loc, vars)
        if instruction[0] == "a":
            coordinates = tuple([int(s) for s in instruction[3:].split(",")])
            s.add(vars[loc + "x"] == coordinates[0])
            s.add(vars[loc + "y"] == coordinates[1])
        elif instruction[0] == "b":  # between X and Y
            start, end = instruction[8:].split(" and ", 1)
            for t in (start, end):
                add_variables(t, vars)
            for ax in ("x", "y"):
                s.add(
                    vars[loc + ax]
                    == vars[start + ax] + (vars[end + ax] - vars[start + ax]) / 2  # pyright: ignore[reportOperatorIssue]
                )
        else:  # -2,+8 from X
            steps, start = instruction.split(" from ")
            add_variables(start, vars)
            offsets = {}
            offsets["x"], offsets["y"] = [int(s) for s in steps.split(",")]
            for ax in "x", "y":
                if offsets[ax] > 0:
                    s.add(vars[loc + ax] == vars[start + ax] + offsets[ax])
                else:
                    s.add(vars[loc + ax] == vars[start + ax] - abs(offsets[ax]))
    print(s)
    print(s.check())
    result = s.model()
    print(f"{result[vars['Xx']]},{result[vars['Xy']]}")


if __name__ == "__main__":
    main()
