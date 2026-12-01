# Advent of Code 2025 - Day 7
# https://adventofcode.com/2025/day/7
# Author: Alexandre MALFREYT

from typing import Tuple

# Comment: ...

# Parse input
with open('input.txt', 'r') as f:
    lines = f.readlines()


# Functions
def find_start(lines: list[str]) -> int:
    return lines[0].index('S')

def step(line: str, streams_pos: list[int]) -> Tuple[list[int], int]:
    """
    Takes a line repr and current streams positions, and returns new streams positions and number of splits occurred.
    When a stream hits a '^', it splits into two streams going left and right.
    
    Example:
    - line: "....^.^...^...."
    - streams_pos: [4, 6, 8, 10]
    Returns: 
    """
    new_streams_pos = set() # avoid duplicates
    splits = 0
    for pos in streams_pos:
        if line[pos] == '^':
            # Split
            new_streams_pos.add(pos - 1)
            new_streams_pos.add(pos + 1)
            splits += 1
        else:
            # Continue straight
            new_streams_pos.add(pos)
    return new_streams_pos, splits

def print_step(line: str, streams_pos: list[int]) -> None:
    line_chars = list(line)
    for pos in streams_pos:
        line_chars[pos] = '|'
    if 'S' in line:
        line_chars[line.index('S')] = 'S'
    print(''.join(line_chars))
    line_chars = ['.'] * len(line)
    for pos in streams_pos:
        line_chars[pos] = '|'
    print(''.join(line_chars))


# Part 1 & 2
def part1(lines: list[str]) -> int:
    total_splits = 0
    streams_pos: list[int] = [find_start(lines)]
    for line in lines[0::2]:
        streams_pos, splits = step(line, streams_pos)
        total_splits += splits
        # print_step(line, streams_pos)
    return total_splits

def part2(lines: list[str]) -> int:
    return ...


# Tests
lines_example = """\
.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............""".splitlines()

assert part1(lines_example) == 21
assert part2(lines_example) == ...


# Results
print(f'Part 1 : {part1(lines)}')
print(f'Part 2 : {part2(lines)}')
