# Advent of Code 2026 - Day 2
# https://adventofcode.com/2026/day/2
# Author: Alexandre MALFREYT

# Comment: ...

# Parse input
with open('input.txt', 'r') as f:
    program = f.read().strip()


# Functions
...


# Part 1 & 2
def part1(program):
    pattern = "roygbv"

    # Exemples:
    # o -> g : 1 -> 3 : +2 car on avance dans le pattern (len(pattern) - 1 + 3)
    # g -> o : 3 -> 1 : +4 car on fait le tour du pattern (len(pattern) - 3 + 1)
    # g -> g : 3 -> 3 : +6 car on fait le tour du pattern (len(pattern) - 3 + 3)
    
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    
    # obbvb : +1 +3 +6 +1 +5 = 16
    
    pos = 0
    total = 0
    for char in program:
        new_pos = pattern.index(char)
        total += (len(pattern) - pos + new_pos) % len(pattern) or len(pattern)
        pos = new_pos
    return total

def part2(program):
    return ...


# Tests
program_example1 = "obbvb"

assert part1(program_example1) == 16
assert part2(program_example1) == ...

program_example2 = "roygbv"

assert part1(program_example2) == 11
assert part2(program_example2) == ...

program_example1 = "vbgyor"

assert part1(program_example1) == 30
assert part2(program_example1) == ...

program_example2 = "vvvvvv"

assert part1(program_example2) == 35
assert part2(program_example2) == ...


# Results
print(f'Part 1 : {part1(program)}')
print(f'Part 2 : {part2(program)}')
