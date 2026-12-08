import sys

import numpy as np

def read(filename:str) -> tuple[str, int, int]:
    file = open(filename)
    seed = file.readline().strip("\n").split(":")[1].lstrip(" ")
    start = int(file.readline().strip("\n").split(":")[1])
    length = int(file.readline().strip("\n").split(":")[1])
    file.close()
    return (seed, start, length)

def extend(seed:str, step:int, start_from_zero=False):
    if start_from_zero:
        return seed + seed[0:step][::-1]
    else:
        return seed + seed[step-1:2*step-1][::-1]

def steps_to_exceed_length(seed_length:int, target_length:int):
    # Analytically, sum_1^n(n) = n(n+1)/2.
    # Therefore, we need to solve a quadratic equation.
    roots = np.roots([0.5, 0.5, seed_length-target_length])
    exact_answer = (roots[0] if roots[0] > 0 else roots[1])
    return int(np.ceil(exact_answer))

def string_length_after_steps(seed_length:int, steps:int) -> int:
    # Helper function for calculating string length after n steps.
    return int(seed_length + steps*(steps+1)/2)

def find_reversed_password(seed_length:int, start:int, length:int):
    # Find the location(s) of the string(s) that the password was constructed from.
    steps_to_exceed_start = steps_to_exceed_length(seed_length, start)
    steps_to_exceed_end = steps_to_exceed_length(seed_length, start+length-1)

    if steps_to_exceed_start == steps_to_exceed_end:
        overshoot = string_length_after_steps(seed_length, steps_to_exceed_start) - start - (length-1)
        reversed_password = (steps_to_exceed_start + overshoot, length) 
        return (reversed_password,)
    else:
        # The head always includes the start.
        # If the start is reached exactly, the head length should be 1.
        head_length = string_length_after_steps(seed_length, steps_to_exceed_start) + 1 - start
        # The head and tail should add up to the total length, if there is nothing in between.
        tail_length = steps_to_exceed_end - (
            string_length_after_steps(seed_length, steps_to_exceed_end)
            - start - length) - 1
        
        head = (steps_to_exceed_start, head_length)
        tail = (2*steps_to_exceed_end-tail_length, tail_length)
        return (head,tail)

def generate_password(seed:str, start:int, length:int) -> str:
    substrings = [(start, length)]
    reverse = False
    while True:
        new_substrings = []
        for substr in substrings:
            if reverse:
                new_substrings += [*find_reversed_password(len(seed), *substr)[::-1]]
            else:
                new_substrings += [*find_reversed_password(len(seed), *substr)]              
        if any([substr[0] < length for substr in new_substrings]):
            break
        substrings = new_substrings
        reverse = not reverse
    steps_needed = max([substr[0] for  substr in substrings])

    extended_seed = seed
    for step in range(steps_needed+1):
        extended_seed = extend(extended_seed, step)

    if reverse:
        return "".join([extended_seed[substr[0]-1:substr[0]-1+substr[1]][::-1]
                for substr in substrings])
    else:
        return "".join([extended_seed[substr[0]-1:substr[0]-1+substr[1]]
                       for substr in substrings])
    

def main():
    seed, start, length = read("day8/data/input.txt")

    password = generate_password(seed, start, length)
    print(f"(Part 1) The password is {password}.")

    password = generate_password(seed, int(1e14+start), length)
    print(f"(Part 2) The password is {password}.")

if __name__ == "__main__":
    sys.exit(main())