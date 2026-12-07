import sys
import re

Coordinate = tuple[int, int]

location_pattern = re.compile("[^\\s]+ is at (\\d+),(\\d+)")

def read_instructions(filename:str) -> list[str]:
    return [line.strip("\n") for line in open(filename)]

def locate_instruction(instructions:list[str], coordinate:str):
    for line in instructions:
        if line.startswith(coordinate):
            return line

def find_coordinate(instructions:list[str], coordinate_name:str) -> Coordinate:
    instruction = locate_instruction(instructions, coordinate_name)
    if location_pattern.match(instruction):
        match = location_pattern.search(instruction)
        x, y = match.groups()
        return (int(x), int(y))

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())