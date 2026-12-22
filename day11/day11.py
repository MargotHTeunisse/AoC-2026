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

def invert(instruction:str, lower_bound:int, upper_bound:int) -> set[tuple[int, int]]:
    match = Accumulator.pattern.match(instruction)
    item_numbers = set()
    if match:
        groups = match.groups()
        if groups[2] == '<' and upper_bound >= int(groups[3]):
            item_numbers.add((max(lower_bound, int(groups[3])), upper_bound))
        if groups[2] == '>' and lower_bound <= int(groups[3]):
            item_numbers.add((lower_bound, min(upper_bound, int(groups[3]))))
        if groups[1]:
            if not groups[2]:
                item_numbers.add((lower_bound - int(groups[1]), upper_bound - int(groups[1])))
            if groups[2] == '<' and lower_bound - int(groups[1]) < int(groups[3]):
                item_numbers.add((lower_bound - int(groups[1]),
                                    min(upper_bound - int(groups[1]), int(groups[3])-1)))
            if groups[2] == '>' and upper_bound - int(groups[1]) > int(groups[3]):
                item_numbers.add((max(lower_bound - int(groups[1]), int(groups[3])+1) ,
                                  upper_bound - int(groups[1])))
        if groups[0]:
            if not groups[2]:
                item_numbers.add((int(groups[0]) - upper_bound, int(groups[0]) - lower_bound))
            if groups[2] == '<' and int(groups[0]) - upper_bound < int(groups[3]):
                item_numbers.add((int(groups[0]) - upper_bound,
                                  min(int(groups[0]) - lower_bound, int(groups[3])-1)))
            if groups[2] == '>' and int(groups[0]) - lower_bound > int(groups[3]):
                item_numbers.add((max(int(groups[0]) - upper_bound, int(groups[3])+1),
                                  int(groups[0]) - lower_bound))
        return combine_ranges(item_numbers)

    raise Exception(f"Instruction {instruction} does not match any pattern.")

def combine_ranges(ranges:set[tuple[int, int]]):
    sorted_ranges = sorted(ranges)
    i = 1
    while i < len(sorted_ranges):
        if  sorted_ranges[i][0] - sorted_ranges[i-1][1] <= 1:
            sorted_ranges.insert(i-1, (sorted_ranges[i-1][0], 
                                       max(sorted_ranges[i-1][1], sorted_ranges[i][1])))
            sorted_ranges.remove(sorted_ranges[i+1])
            sorted_ranges.remove(sorted_ranges[i])
        else:
            i += 1
    return sorted_ranges

def inverse_accumulate(accumulator_instructions:list[str], item_number:int) -> set[int]:
    queue = [(item_number, item_number)]
    for i, instruction in enumerate(accumulator_instructions[::-1]):
        location_ids = []
        for lower_bound, upper_bound in queue:
            location_ids += invert(instruction, lower_bound, upper_bound)
        # If there is a conditional, try to combine ranges;
        # without a conditional it's just a shift.
        if ">" in instruction or "<" in instruction:
            location_ids = combine_ranges(location_ids)
        queue = location_ids
        print(f"{i}. {instruction}; {determine_number_of_ids(queue)} IDs")
    return location_ids

def determine_number_of_ids(ranges:list[tuple[int, int]]):
    return sum([upper_bound - lower_bound + 1
                   for lower_bound, upper_bound
                   in ranges])

def main():
    accumulator_instructions = read_instructions("day11/data/input.txt")

    print(f"(Part 1) The location ID is {accumulate(accumulator_instructions, 2026)}.")

    ranges = inverse_accumulate(accumulator_instructions, 2026)
    num_ids = determine_number_of_ids(ranges)
    print(f"(Part 2) The item number 2026 produces {num_ids} location ids.")

if __name__ == "__main__":
    sys.exit(main())