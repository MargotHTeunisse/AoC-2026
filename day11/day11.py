import sys
import re

class Accumulator:
    pattern = re.compile("acc = (?:(\\d+) - acc|acc \+ (-?\\d+))")

    def __init__(self, starting_value:int):
        self.value = starting_value

    def process(self, instruction:str):
        match = self.pattern.match(instruction)
        if match:
            groups = match.groups()
            if groups[0]:
                self.value = int(groups[0]) - self.value
            else:
                self.value += int(groups[1])
        else:
            raise Exception(f"Instruction {instruction} does not match any pattern.")
        

def read_instructions(filename:str) -> list[str]:
    return [line.strip("\n") for line in open(filename)]

def accumulate(accumulator_instructions:list[str], item_number:int) -> int:
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())