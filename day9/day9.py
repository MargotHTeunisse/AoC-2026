import sys

import numpy as np

Mainboard = np.typing.ArrayLike

def read_mainboard(filename:str) -> Mainboard:
    return np.array([[el for el in line.strip("\n")] for line in open(filename)])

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
    if is_blocked(mainboard, row, col, 'left'):
        if is_blocked(mainboard, row, col, 'right'):
            return "|"
        if is_blocked(mainboard, row, col, 'top'):
            return "F"
        if is_blocked(mainboard, row, col, 'bot'):
            return "L"
    if is_blocked(mainboard, row, col, 'right'):
        if is_blocked(mainboard, row, col, 'top'):
            return "7"
        if is_blocked(mainboard, row, col, 'bot'):
            return "J"
    if is_blocked(mainboard, row, col, 'top') and is_blocked(mainboard, row, col, 'bot'):
        return "-"

    # Check if two sides are open
    if is_open(mainboard, row, col, 'top'):
        if is_open(mainboard, row, col, 'bot'):
            return "|"
        if is_open(mainboard, row, col, 'right'):
            return "L"
        if is_open(mainboard, row, col, 'left'):
            return "J"
    if is_open(mainboard, row, col, 'bot'):
        if is_open(mainboard, row, col, 'right'):
            return "F"
        if is_open(mainboard, row, col, 'left'):
            return "7"
    if is_open(mainboard, row, col, 'left') and is_open(mainboard, row, col, 'right'):
        return "-"

def _repair_from_queue(damaged_mainboard:Mainboard, 
                       queue:set[tuple[int, int]])-> tuple[Mainboard, set[tuple[int, int]]]:
    mainboard = damaged_mainboard.copy()
    height = len(mainboard)
    width = len(mainboard[0])
    repairs = {}
    for (i, j) in queue:
        trace = determine_repair(mainboard, i, j)
        if trace != None:
            repairs[(i, j)] = trace

    for (i, j) in repairs:
        mainboard[i, j] = repairs[(i, j)]

    queue = {(i, j) for i in range(height) for j in range(width)
                 if ((i+1, j) in repairs or (i-1, j) in repairs
                 or (i, j+1) in repairs or (i, j-1)  in repairs)
                 and mainboard[i, j] == '.'}
    return mainboard, queue

def repair_partial(damaged_mainboard:Mainboard) -> Mainboard:
    mainboard = damaged_mainboard
    queue = {(i, j) for i in range(len(mainboard))
             for j in range(len(mainboard[0]))
             if mainboard[i][j] == '.'}
    
    while any(queue):
        mainboard, queue = _repair_from_queue(mainboard, queue)

    return mainboard

def repair(damaged_mainbaord:Mainboard) -> Mainboard:
    pass

def determine_printing_time(mainboard:Mainboard) -> int:
    printing_times = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    to_print = {(i, j) for i in range(len(mainboard))
                for j in range(len(mainboard[0]))
                if mainboard[i, j] in printing_times}
    return sum([(1+i+1000*j)*printing_times[mainboard[i, j]]
                for (i, j) in to_print])

def main():
    damaged_mainboard = read_mainboard("day9/data/input.txt")

    partial_mainboard = repair_partial(damaged_mainboard)
    print("(Part 1) The printing time is",
          f" {determine_printing_time(partial_mainboard)} microseconds.")

if __name__ == "__main__":
    sys.exit(main())