# Advent of Code 2026 - Day 2
# https://adventofcode.com/2026/day/2
# Author: Alexandre MALFREYT

# Comment:
# Pas la solution la plus optimisée ou compacte pour la partie 2,
# Au lieu de brute force on aurait pu parcourir le pattern à l'envers pour trouver le caractère le plus loin dans le pattern à chaque étape

# Parse input
with open('input.txt', 'r') as f:
    program = f.read().strip()

pattern = "roygbv"

def step_to_next_color(current_color: int | str, next_color: int | str) -> int:
    current_index = pattern.index(current_color) if isinstance(current_color, str) else current_color
    next_index = pattern.index(next_color) if isinstance(next_color, str) else next_color

    steps = (len(pattern) - current_index + next_index) % len(pattern)
    return steps if steps != 0 else len(pattern)

def compute_steps(program: str) -> int:
    # Exemples:
    # o -> g : 1 -> 3 : +2 car on avance dans le pattern (len(pattern) - 1 + 3)
    # g -> o : 3 -> 1 : +4 car on fait le tour du pattern (len(pattern) - 3 + 1)
    # g -> g : 3 -> 3 : +6 car on fait le tour du pattern (len(pattern) - 3 + 3)

    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...

    # obbvb : +1 +3 +6 +1 +5 = 16

    pos = 0
    total = 0
    for char in program:
        # new_pos = pattern.index(char)
        # total += (len(pattern) - pos + new_pos) % len(pattern) or len(pattern)
        # pos = new_pos
        total += step_to_next_color(pos, char)
        pos = pattern.index(char)
    return total


def find_best_program(program: str) -> str:
    # Algo de tri selection pour trouver le prochain caractère le plus loin dans le pattern (pour parcourir le plus de distance possible)

    best_program = program
    best_total = -1

    # On essaye chaque couleur comme point de départ pour trouver le meilleur programme
    for start_color in dict.fromkeys(program):
        candidate = list(program)
        start_index = candidate.index(start_color)
        candidate[0], candidate[start_index] = candidate[start_index], candidate[0]

        # Avec le premier caractère fixé, on trie le reste du programme pour trouver la distance totale maximale
        for i in range(len(candidate) - 1):
            best_index = i
            best_distance = 0

            # On cherche le caractère le plus loin dans le pattern pour le mettre à la position i + 1
            for j in range(i + 1, len(candidate)):
                distance = step_to_next_color(candidate[i], candidate[j])
                if distance > best_distance:
                    best_distance = distance
                    best_index = j
                    if best_distance == len(pattern):
                        break  # Can't get better than this

            candidate[i + 1], candidate[best_index] = candidate[best_index], candidate[i + 1]

        candidate = "".join(candidate)
        total = compute_steps(candidate)
        # Si on trouve un programme avec une distance totale plus grande (avec un point de départ différent), on le garde comme meilleur programme
        if total > best_total:
            best_program = candidate
            best_total = total

    return best_program




def fond_best_program_fast(program: str) -> str:
    # Ecrit par Github Copilot à partir de l'idée suivante :
    # Parcourt le pattern à l'envers pour trouver directement la couleur
    # restante qui maximise le déplacement depuis la couleur courante.

    best_program = program
    best_total = -1

    for start_color in dict.fromkeys(program):
        candidate = list(program)
        start_index = candidate.index(start_color)
        candidate[0], candidate[start_index] = candidate[start_index], candidate[0]

        for i in range(len(candidate) - 1):
            current_index = pattern.index(candidate[i])
            for offset in range(len(pattern)):
                desired_color = pattern[(current_index - offset) % len(pattern)]
                try:
                    best_index = candidate.index(desired_color, i + 1)
                except ValueError:
                    continue
                candidate[i + 1], candidate[best_index] = candidate[best_index], candidate[i + 1]
                break

        candidate = "".join(candidate)
        total = compute_steps(candidate)
        if total > best_total:
            best_program = candidate
            best_total = total

    return best_program




# Part 1 & 2
def part1(program):
    return compute_steps(program)

def part2(program):
    best_program = find_best_program(program)
    return compute_steps(best_program)


# Tests
## Part 1
program_example1 = "obbvb"
assert compute_steps(program_example1) == 16

program_example2 = "roygbv"
assert compute_steps(program_example2) == 11

program_example3 = "vbgyor"
assert compute_steps(program_example3) == 30

program_example4 = "vvvvvv"
assert compute_steps(program_example4) == 35

## Part 2
program_example1 = "rybryb"
program_example2 = "vrvbvg"
program_example3 = "groovyyoyo"
program_example4 = "roygbvroygbvroygbv"

program_example1_best = find_best_program(program_example1)
assert program_example1_best == "rrbbyy"
assert compute_steps(program_example1_best) == 32

program_example2_best = find_best_program(program_example2)
assert program_example2_best == "rvvvbg"
assert compute_steps(program_example2_best) == 33

program_example3_best = find_best_program(program_example3)
assert compute_steps(program_example3_best) == 55

program_example4_best = find_best_program(program_example4)
assert compute_steps(program_example4_best) == 103

# Tests for the fast version of the part 2 method
assert fond_best_program_fast(program_example1) == program_example1_best
assert fond_best_program_fast(program_example2) == program_example2_best
assert fond_best_program_fast(program_example3) == find_best_program(program_example3)
assert fond_best_program_fast(program_example4) == find_best_program(program_example4)

# Results
print(f'Part 1 : {part1(program)}')
print(f'Part 2 : {part2(program)}')
