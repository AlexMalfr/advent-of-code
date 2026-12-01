# Advent of Code 2026 - Day 1
# https://adventofcode.com/2026/day/1
# Author: Alexandre MALFREYT

# Comment:
# I'm trying to solve Advent of Code by hand (because solving it with AI would make no sense)
# It's been so long since I wrote code entirely by hand, I feel so rusty...

# Parse input
with open('input.txt', 'r') as f:
    ids = [int(x.strip()) for x in f.readlines()]


# Functions
def get_counts(ids):
    counts = {}
    for id in ids:
        counts[id] = counts.get(id, 0) + 1
    return counts

def product(lst):
    result = 1
    for x in lst:
        result *= x
    return result


# Part 1 & 2
def part1(ids):
    counts = get_counts(ids)
    return product(sorted(counts.keys(), key=lambda x: counts[x], reverse=True)[:3])

def part2(ids):
    counts = get_counts(ids)
    return product(sorted(counts.keys(), key=lambda x: counts[x], reverse=False)[:3])


# Tests
text_example1 = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

assert part1(text_example1) == 186276
assert part2(text_example1) == 193050


# Results
print(f'Part 1 : {part1(ids)}')
print(f'Part 2 : {part2(ids)}')
