# Advent of Code 2026 - Day 3
# https://adventofcode.com/2026/day/3
# Author: Alexandre MALFREYT

# Comment: ...

import itertools

# Parse input
with open('input.txt', 'r') as f:
    forest = [[x for x in y.strip()] for y in f.readlines()] # For grid input


# Functions
def find_all_squares(forest):
    count = 0
    for (x1, y1) in itertools.product(range(len(forest)), range(len(forest[0]))):
        x2, y2 = x1+1, y1+1
        while x2 < len(forest) and y2 < len(forest[0]):
            if all(forest[x][y] == '#' for (x, y) in itertools.product([x1, x2], [y1, y2])):
                count += 1
            x2 += 1
            y2 += 1
    return count

# Part 1 & 2
def part1(forest):
    return find_all_squares(forest)

def part2(forest):
    ...


# Tests
forest_examples = [
    (["#...#", ".....", ".....", ".....", "#...#"], 1),
    ([".#..#", ".....", ".....", ".#..#", "....."], 1),
    ([".....", ".....", ".##..", ".##..", "....."], 1),
    (["#.###", ".##.#", "##.##", ".#.#.", ".##.#"], 1),
    (["#..#", ".##.", ".##.", "#..#"], 2),
    (["#...#", ".....", "..#.#", ".....", "#.#.#"], 2),
    (["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"], 2),
    ([".##..", ".##.#", ".....", "#.##.", "..##."], 2),
    (["#.#.#", ".....", "#.#.#", ".....", "#.#.#"], 5),
    (["#####", "#####", "#####", "#####", "#####"], 30),
]

for forest_example, expected in forest_examples:
    result = part1(forest_example)
    assert result == expected, f"Test failed for forest: {forest_example}. Expected {expected}, got {result}"


# Results
print(f'Part 1 : {part1(forest)}')
print(f'Part 2 : {part2(forest)}')
