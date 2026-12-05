import re
import numpy as np
import itertools
import sys

from typing import Generator

def process_button_presses(button_presses:str) -> int:
    pattern = re.compile("\\[([^\\]]*)\\]")
    replace_pattern = re.compile("(\\d)->(\\d)")

    result = 0
    for match in pattern.finditer(button_presses):
        button = match.groups()[0]

        if button.isdigit():
            if len(str(result)) < 4:
                result = int(str(result) + button)
            continue

        if button.startswith('*'):
            new_result = result*int(button[1:])
            if len(str(new_result)) < 5:
                result = new_result
            continue

        if button.startswith('/'):
            result //= int(button[1:])
            continue

        if replace_pattern.match(button):
            source, target = replace_pattern.search(button).groups()
            result = int(str(result).replace(source, target))
            continue

        if button == "bksp":
            result //= 10
            continue

        if button == "oct":
            new_result = int(np.base_repr(result, 8))
            if len(str(new_result)) < 5:
                result = new_result
            continue

        raise Exception(f"Button [{button}] could not be processed.")

    return result

def generate_max_three_button_combinations(buttons:list[str]) -> Generator[str]:
    for num_presses in range(4):
        for combination in itertools.product(buttons, repeat=num_presses):
            yield "".join(combination)

def find_possible_results_max_three(buttons:str):
    return  {process_button_presses(button_presses)
            for button_presses in generate_max_three_button_combinations(buttons.split())}

def find_possible_results(buttons:str):
    queue = {0}
    visited = set()
    while len(queue) > 0:
        current = queue.pop()
        for button in buttons.split():
            result = process_button_presses(f"[{current}]"+button)
            if not result in visited:
                queue.add(result)
        visited.add(current)
    return visited


def main():
    file = open("day5/data/input.txt")
    buttons = file.readline().strip("\n")
    file.close()

    print(f"(Part 1) Sum of possible results for max. 3 presses: {sum(find_possible_results_max_three(buttons))}")

    print(f"(Part 2) Sum of possible results for arbitrary presses: {sum(find_possible_results(buttons))}")

if __name__ == "__main__":
    sys.exit(main())