import sys

Coordinate = tuple[int, int]

def read_instructions(filename:str) -> list[str]:
    return [line.strip("\n") for line in open(filename)]

def locate_instruction(instructions:list[str], coordinate:str):
    for line in instructions:
        if line.startswith(coordinate):
            return line

def find_coordinate(instructions:list[str], coordinate_name:str) -> Coordinate:
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())