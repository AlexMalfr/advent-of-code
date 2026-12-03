# Advent of Code 2026 - Day 3
# https://adventofcode.com/2026/day/3
# Author: Alexandre MALFREYT

# Comment: Used AI for part 2, unfortunately my brain cannot process that alone...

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

def find_all_squares_with_rotation(forest):
    count = 0

    height, width = len(forest), len(forest[0])
    min_dimension = min(height, width)
    for a in range(0, min_dimension):
        for b in range(1, min_dimension - a):
            for x, y in itertools.product(range(height - (a + b)), range(width - (a + b))):
                corners = (
                    (x, y + a),
                    (x + a, y + a + b),
                    (x + a + b, y + b),
                    (x + b, y),
                )
                if all(forest[cx][cy] == '#' for cx, cy in corners):
                    count += 1
    return count

# Part 1 & 2
def part1(forest):
    return find_all_squares(forest)

def part2(forest):
    return find_all_squares_with_rotation(forest)


# Tests
## Part 1
forest_examples_1 = [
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

for forest_example, expected in forest_examples_1:
    result = find_all_squares(forest_example)
    assert result == expected, f"Test failed for forest for part 1: {forest_example}. Expected {expected}, got {result}"

## Part 2
forest_examples_2 = [
    (["#...#", ".....", ".....", ".....", "#...#"], 1),
    ([".#...", "....#", ".....", "#....", "...#."], 1),
    (["..#..", ".....", "#...#", ".....", "..#.."], 1),
    (["....#..", ".......", "#......", ".......", "......#", ".......", "..#...."], 1),
    (["#..#..#", ".......", ".......", "#..#..#", ".......", ".......", "#..#..#"], 6),
    (["..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."], 6),
    (["#.###", ".##.#", "##.##", ".#.#.", ".##.#"], 5),
    (["#######", "#######", "#######", "#######", "#######", "#######", "#######"], 196),
]

for forest_example, expected in forest_examples_2:
    result = find_all_squares_with_rotation(forest_example)
    assert result == expected, f"Test failed for forest for part 2: {forest_example}. Expected {expected}, got {result}"

# Results
print(f'Part 1 : {part1(forest)}')
print(f'Part 2 : {part2(forest)}')
