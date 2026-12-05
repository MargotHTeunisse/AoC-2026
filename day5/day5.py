import re
import numpy as np
import itertools

from typing import Generator

def process_button_presses(button_presses:str) -> int:
    pattern = re.compile("\[([^\]]*)\]")
    replace_pattern = re.compile("(\d) -> (\d)")

    result = 0
    for match in pattern.finditer(button_presses):
        button = match.groups()[0]

        if button.isdigit():
            result += int(button)
            continue

        if button.startswith('*'):
            result *= int(button[1:])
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
            result = int(np.base_repr(result, 8))
            continue

        raise Exception(f"Button [{button}] could not be processed.")

    return result

def generate_button_sequences(buttons:list[str]) -> Generator[str]:
    for permutation in itertools.permutations(buttons):
        yield "".join(permutation)