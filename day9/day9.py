import sys

from typing import Iterable

Mainboard = Iterable[Iterable[str]]

def read_mainboard(filename:str) -> Mainboard:
    return [line.strip("\n") for line in open(filename)]

def determine_repair(mainboard:Mainboard, row:int, col:int) -> str:
    height = len(mainboard)
    width = len(mainboard[0])
    for corner, trace in zip(
        [(0, 0), (0, width-1), (height-1, 0), (height-1, width-1)],
        ['F', '7', 'L', 'J']):
        if (row, col) == corner:
            return trace

    if (mainboard[row][col-1] in "|7J#" and mainboard[row][col+1] in "|LF#"):
        return "|"
            
    if (mainboard[row-1][col] in "|F7" and mainboard[row+1][col] in "|JL"):
        return "|"

def repair_where_possible(mainboard:Mainboard) -> Mainboard:
    pass

def determine_printing_time(mainboard:Mainboard) -> int:
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main)