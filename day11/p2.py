"""
So many stages in this one.
Workable idea + "why is this so slow" * 12 = this is fine
- backtracking was good, but too many numbers
- ranges are good, but so many list operations
- linked list is maybe good but didn't help a lot - fun to implement at least
- final 3 steps still blow up
- integration of ranges slow:
    - sort new ranges by descending upper bound first so that new ranges are usually integrated as much to the left as possible
    - probably an ordered structure instead of the linked list might have worked as well
"""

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


class Range:
    def __init__(self, lower, upper):
        self.lower = lower
        self.upper = upper
        self.prev = None
        self.next = None

    def length(self):
        return self.upper - self.lower + 1

    def copy_add(self, val) -> "Range":
        return Range(self.lower + val, self.upper + val)

    def copy_sub_from(self, val) -> "Range":
        return Range(val - self.upper, val - self.lower)  # bounds switch around I think

    def contains(self, value):
        return value >= self.lower and value <= self.upper

    def __repr__(self) -> str:
        return f"({self.lower} - {self.upper})"


class Ranges:
    def __init__(self):
        self.first = None
        self.last = None

    def length(self):
        length = 0
        current = self.first
        while current != None:
            current = current.next
            length += 1
        return length

    def items(self):
        current = self.first
        while current:
            yield current
            current = current.next

    def _insert_before(self, range, new_range):
        new_range.next = range
        new_range.prev = range.prev
        range.prev = new_range
        if new_range.prev:
            new_range.prev.next = new_range
        else:
            self.start = new_range
        self._check_and_fuse(new_range)

    def _check_and_fuse(self, range):
        if range.prev and range.prev.upper + 1 == range.lower:
            range.lower = range.prev.lower
            self._delete(range.prev)
        if range.next and range.next.lower - 1 == range.upper:
            range.upper = range.next.upper
            self._delete(range.next)

    def _delete(self, range):
        if range == self.first:
            self.first = range.next
        if range == self.last:
            self.last = range.prev
        if range.prev:
            range.prev.next = range.next
        if range.next:
            range.next.prev = range.prev

    def integrate(self, range):
        if self.first == None or self.last == None:  # make the "compiler" happy
            self.first = range
            self.last = range
            return

        if range.upper < self.first.lower:
            if range.upper + 1 == self.first.lower:
                self.first.lower = range.lower
            else:
                range.next = self.first
                range.next.prev = range
                self.first = range
            return
        if range.lower > self.last.upper:
            if range.lower - 1 == self.last.upper:
                self.last.upper = range.upper
            else:
                self.last.next = range
                range.prev = self.last
                self.last = range
            return

        first_overlap = None
        last_overlap = None
        insert_before = None
        current_range = self.first
        while current_range != None:
            if range.contains(current_range.lower) or range.contains(
                current_range.upper
            ):
                if not first_overlap:
                    first_overlap = current_range
                last_overlap = current_range
            if current_range.upper > range.upper or current_range.lower > range.upper:
                insert_before = current_range
                break
            current_range = current_range.next
        if not first_overlap or not last_overlap:  # no overlap found
            self._insert_before(insert_before, range)
        else:
            new_range = Range(
                min(first_overlap.lower, range.lower),
                max(last_overlap.upper, range.upper),
            )

            if first_overlap.prev:
                new_range.prev = first_overlap.prev
                new_range.prev.next = new_range
            else:
                self.first = new_range

            if last_overlap.next:
                new_range.next = last_overlap.next
                new_range.next.prev = new_range
            else:
                self.last = new_range

            self._check_and_fuse(new_range)


def step_back(
    range: Range, is_conditional: bool, operator, thresh, first_arg: str, i_four: int
):
    new_ranges = []
    pre_range = (
        range.copy_add(-i_four)
        if first_arg[0] == "a"
        else range.copy_sub_from(int(first_arg))
    )
    if is_conditional:
        if operator == ">":
            if range.lower > thresh:  # no values in range to consider
                pass  # complete range above thresh
            else:
                upper_end = min(thresh, range.upper)  # biggest number up to thresh
                new_ranges.append(Range(range.lower, upper_end))
            # check which pre-image values satisfy condition and take them
            if pre_range.upper <= thresh:
                pass
            else:
                lower_end = max(thresh + 1, pre_range.lower)
                relevant_pre_range = Range(lower_end, pre_range.upper)
                new_ranges.append(relevant_pre_range)
        else:  # operator == "<":
            if range.upper < thresh:  # no values in range to consider
                pass  # complete range above thresh
            else:
                lower_end = max(thresh, range.lower)  # smallest number up to thresh
                new_ranges.append(Range(lower_end, range.upper))
            # check which pre-image values satisfy condition and take them
            if pre_range.lower >= thresh:
                pass
            else:
                upper_end = min(thresh - 1, pre_range.upper)
                relevant_pre_range = Range(pre_range.lower, upper_end)
                new_ranges.append(relevant_pre_range)
    else:
        return [pre_range]
    return new_ranges


def solve(data, _) -> None:
    instrs = data[::-1]
    ranges = Ranges()
    ranges.integrate(Range(2026, 2026))
    for i, line in enumerate(instrs):
        print(f"Step {i}/{len(data) - 1}: {ranges.length()}")
        instr = line.split(" ")
        is_conditional = len(instr) > 5
        operator = instr[-2]
        thresh = int(instr[-1]) if len(instr) > 5 else 0
        first_arg = instr[2]
        i_four = int(instr[4]) if instr[2][0] == "a" else 0
        new_ranges = Ranges()
        ranges_to_add = []
        for range in ranges.items():
            ranges_to_add += step_back(
                range, is_conditional, operator, thresh, first_arg, i_four
            )
        ranges_to_add.sort(key=lambda r: -r.lower)  # this 1 is incredibly important
        for new_range in ranges_to_add:
            new_ranges.integrate(new_range)
        ranges = new_ranges
    print(sum([range.length() for range in ranges.items()]))


if __name__ == "__main__":
    main()
