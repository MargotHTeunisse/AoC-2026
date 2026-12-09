import sys

import numpy as np

Mainboard = np.typing.ArrayLike

def read_mainboard(filename:str) -> Mainboard:
    return [[el for el in line.strip("\n")] for line in open(filename)]

def is_blocked(mainboard:Mainboard, row:int, col:int, side:str):
    match side:
        case 'top':
            if row == 0:
                return True
            return mainboard[row-1][col] in "-LJ#"
        case 'bot':
            if row == len(mainboard) - 1:
                return True
            return mainboard[row+1][col] in "-F7#"
        case 'left':
            if col == 0:
                return True
            return mainboard[row][col-1] in "|7J#"
        case 'right':
            if col == len(mainboard[0]) - 1:
                return True
            return mainboard[row][col+1] in "|FL#"
        case _:
            raise Exception("Given side is not valid: must be top, bot, left or right.")

def is_open(mainboard:Mainboard, row:int, col:int, side:str):
    match side:
        case 'top':
            if row == 0:
                return False
            return mainboard[row-1][col] in "|F7"
        case 'bot':
            if row == len(mainboard) - 1:
                return False
            return mainboard[row+1][col] in "|LJ"
        case 'left':
            if col == 0:
                return False
            return mainboard[row][col-1] in "-LF"
        case 'right':
            if col == len(mainboard[0]) - 1:
                return False
            return mainboard[row][col+1] in "-7J"
        case _:
            raise Exception("Given side is not valid: must be top, bot, left or right.")
    

def determine_repair(mainboard:Mainboard, row:int, col:int) -> str:
    height = len(mainboard)
    width = len(mainboard[0])
    for corner, trace in zip(
        [(0, 0), (0, width-1), (height-1, 0), (height-1, width-1)],
        ['F', '7', 'L', 'J']):
        if (row, col) == corner:
            return trace

    # Check if two sides are blocked
    if mainboard[row][col-1] in "|7J#":
        if mainboard[row][col+1] in "|LF#":
            return "|"
        if mainboard[row-1][col] in "-LJ#":
            return "F"
        if mainboard[row+1][col] in "-F7#":
            return "L"
    if mainboard[row][col+1] in "|LF#":
        if mainboard[row-1][col] in "-LJ#":
            return "7"
        if mainboard[row+1][col] in "-F7#":
            return "J"
    if mainboard[row-1][col] in "-LJ#" and mainboard[row+1][col] in "-F7#":
        return "-"

    # Check if two sides are open
    if mainboard[row-1][col] in "|F7":
        if mainboard[row+1][col] in "|JL":
            return "|"
        if mainboard[row][col+1] in "-7J":
            return "L"
        if mainboard[row][col-1] in "-FL":
            return "J"
    if mainboard[row+1][col] in "|JL":
        if mainboard[row][col+1] in "-7J":
            return "F"
        if mainboard[row][col-1] in "-FL":
            return "7"
    if mainboard[row][col+1] in "-7J" and mainboard[row][col-1] in "-FL":
        return "-"
        

def repair_where_possible(mainboard:Mainboard) -> Mainboard:
    pass

def determine_printing_time(mainboard:Mainboard) -> int:
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main)