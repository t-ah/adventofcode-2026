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
    instructions = {}
    coordinates = {}
    for line in data:
        loc, instruction = line.split(" is ", 1)
        instructions[loc] = instruction
    shovel_coordinates = find_coordinates("SHOVEL", instructions, coordinates)
    print(f"{shovel_coordinates[0]},{shovel_coordinates[1]}")


def find_coordinates(target, instructions, known_coordinates) -> tuple[int, ...]:
    if target in known_coordinates:
        return known_coordinates[target]
    instruction = instructions[target]
    if instruction[0] == "a":  # at 123,456
        coordinates = tuple([int(s) for s in instruction[3:].split(",")])
        known_coordinates[target] = coordinates
        return coordinates
    elif instruction[0] == "b":  # between X and Y
        targets = instruction[8:].split(" and ", 1)
        c1 = find_coordinates(targets[0], instructions, known_coordinates)
        c2 = find_coordinates(targets[1], instructions, known_coordinates)
        dx = c1[0] - c2[0]
        dy = c1[1] - c2[1]
        coordinates = c2[0] + dx // 2, c2[1] + dy // 2
        known_coordinates[target] = coordinates
        return coordinates
    else:  # -2,+8 from X
        steps, start = instruction.split(" from ")
        start_coordinates = find_coordinates(start, instructions, known_coordinates)
        dx, dy = [int(s) for s in steps.split(",")]
        coordinates = start_coordinates[0] + dx, start_coordinates[1] + dy
        known_coordinates[target] = coordinates
        return coordinates


if __name__ == "__main__":
    main()
