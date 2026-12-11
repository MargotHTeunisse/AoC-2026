import sys
import re

class Accumulator:
    pattern = re.compile("acc = (?:(-?\\d+) - acc|acc \\+ (-?\\d+))(?: if acc ([<>]) (-?\\d+))?")

    def __init__(self, starting_value:int):
        self.value = starting_value

    def process(self, instruction:str):
        match = self.pattern.match(instruction)
        if match:
            groups = match.groups()
            result = self.value
            if groups[0]:
                result = int(groups[0]) - self.value
            else:
                result += int(groups[1])
            if groups[2] == None or (groups[2] == '<' and self.value < int(groups[3])
            or groups[2] == '>' and self.value > int(groups[3])):
                self.value = result
        else:
            raise Exception(f"Instruction {instruction} does not match any pattern.")
        

def read_instructions(filename:str) -> list[str]:
    return [line.strip("\n") for line in open(filename)]

def accumulate(accumulator_instructions:list[str], item_number:int) -> int:
    acc = Accumulator(item_number)
    for instruction in accumulator_instructions:
        acc.process(instruction)
    return acc.value

def invert(instruction:str, location_id) -> set[int]:
    match = Accumulator.pattern.match(instruction)
    if match:
        groups = match.groups()
        if groups[1]:
            if not groups[2]:
                return {location_id - int(groups[1])}
            if groups[2] == '<':
                item_numbers = set()
                if location_id >= int(groups[3]):
                    item_numbers.add(location_id)
                if location_id - int(groups[1]) < int(groups[3]):
                    item_numbers.add(location_id - int(groups[1]))
                return item_numbers
            if groups[2] == '>':
                item_numbers = set()
                if location_id <= int(groups[3]):
                    item_numbers.add(location_id)
                if location_id - int(groups[1]) > int(groups[3]):
                    item_numbers.add(location_id - int(groups[1]))
                return item_numbers
        if groups[0] and not groups[2]:
            return {int(groups[0]) - location_id}

    raise Exception(f"Instruction {instruction} does not match any pattern.")

def inverse_accumulate(accumulator_instructions:list[str], location_id:int) -> set[int]:
    pass

def main():
    accumulator_instructions = read_instructions("day11/data/input.txt")

    print(f"(Part 1) The location ID is {accumulate(accumulator_instructions, 2026)}.")

if __name__ == "__main__":
    sys.exit(main())