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
    item_numbers = set()
    if match:
        groups = match.groups()
        if (groups[2] == '<' and location_id >= int(groups[3])
            or groups[2] == '>' and location_id <= int(groups[3])):
            item_numbers.add(location_id)
        if groups[1]:
            if (not groups[2] 
                or groups[2] == '<' and location_id - int(groups[1]) < int(groups[3])
                or groups[2] == '>' and location_id - int(groups[1]) > int(groups[3])):
                item_numbers.add(location_id - int(groups[1]))
        if groups[0]:
            if (not groups[2] 
                or groups[2] == '<' and int(groups[0]) - location_id < int(groups[3])
                or groups[2] == '>' and int(groups[0]) - location_id > int(groups[3])):
                item_numbers.add(int(groups[0]) - location_id)
        return item_numbers

    raise Exception(f"Instruction {instruction} does not match any pattern.")

def inverse_accumulate(accumulator_instructions:list[str], starting_id:int) -> set[int]:
    queue = {starting_id}
    for instruction in accumulator_instructions[::-1]:
        item_numbers = set()
        for location_id in queue:
            item_numbers |= invert(instruction, location_id)
        queue = item_numbers
    return item_numbers
        


def main():
    accumulator_instructions = read_instructions("day11/data/input.txt")

    print(f"(Part 1) The location ID is {accumulate(accumulator_instructions, 2026)}.")

if __name__ == "__main__":
    sys.exit(main())