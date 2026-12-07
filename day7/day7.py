import sys
import re

Coordinate = tuple[int, int]

location_pattern = re.compile("[^\\s]+ is at (-?\\d+),(-?\\d+)")
offset_pattern = re.compile("[^\\s]+ is ([+-]\\d+),([+-]\\d+) from ([^\\s]+)")
between_pattern = re.compile("[^\\s]+ is between ([^\\s]+) and ([^\\s]+)")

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

    if offset_pattern.match(instruction):
        match = offset_pattern.search(instruction)
        x_offset, y_offset, origin = match.groups()
        x, y = find_coordinate(instructions, origin)
        return (x + int(x_offset), y + int(y_offset))

    if between_pattern.match(instruction):
        match = between_pattern.search(instruction)
        x1, y1 = find_coordinate(instructions, match.groups()[0])
        x2, y2 = find_coordinate(instructions, match.groups()[1])
        return ((x1+x2)/2, (y1+y2)/2)

    raise Exception(f"No match found for instruction '{instruction}'")

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())