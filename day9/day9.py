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
    

def determine_repair(mainboard:Mainboard, row:int, col:int) -> set[str]:
    repair_options = {'F', '7', 'L', 'J', '-', '|'}
            
    if is_blocked(mainboard, row, col, 'left'):
        repair_options -= {'-', 'J', '7'}
    elif is_open(mainboard, row, col, 'left'):
        repair_options -= {'|', 'F', 'L'}

    if is_blocked(mainboard, row, col, 'right'):
        repair_options -= {'-', 'F', 'L'}
    elif is_open(mainboard, row, col, 'right'):
        repair_options -= {'|', 'J', '7'}

    if is_blocked(mainboard, row, col, 'top'):
        repair_options -= {'|', 'L', 'J'}
    elif is_open(mainboard, row, col, 'top'):
        repair_options -= {'-', '7', 'F'}

    if is_blocked(mainboard, row, col, 'bot'):
        repair_options -= {'|', 'F', '7'}
    elif is_open(mainboard, row, col, 'bot'):
        repair_options -= {'-', 'L', 'J'}

    return repair_options

def _repair_from_queue(damaged_mainboard:Mainboard, 
                       queue:set[tuple[int, int]])-> tuple[bool, Mainboard, set[tuple[int, int]]]:
    mainboard = damaged_mainboard.copy()
    height = len(mainboard)
    width = len(mainboard[0])
    full_circuit_length = np.sum(mainboard != '#')
    repairs = {}
    for (i, j) in queue:
        repair_options = determine_repair(mainboard, i, j)
        if len(repair_options) == 0:
            # If there is a conflict, the repair cannot be carried out.
            return (False, mainboard, None)
        if len(repair_options) == 1:
            repairs[(i, j)] = repair_options.pop()

    for (i, j) in repairs:
        mainboard[i, j] = repairs[(i, j)]
        circuit = determine_circuit(mainboard, i, j)
        # For each repair carried out, check immediately if it completes a circuit.
        if not circuit:
            continue
        if len(circuit) < full_circuit_length:
            return (False, mainboard, None)

    queue = {(i, j) for i in range(height) for j in range(width)
                 if ((i+1, j) in repairs or (i-1, j) in repairs
                 or (i, j+1) in repairs or (i, j-1)  in repairs)
                 and mainboard[i, j] == '.'}
    return (True, mainboard, queue)

def repair_partial(damaged_mainboard:Mainboard,
                   queue:set[tuple[int, int]]=None) -> Mainboard:
    mainboard = damaged_mainboard
    if queue == None:
        queue = {(i, j) for i in range(len(mainboard))
             for j in range(len(mainboard[0]))
             if mainboard[i][j] == '.'}
    
    while any(queue):
        valid, mainboard, queue = _repair_from_queue(mainboard, queue)
        if not valid:
            raise Exception("Cannot do partial repair; mainboard is invalid.")

    return mainboard

def determine_circuit(mainboard:Mainboard, row:int, col:int)-> set[tuple[int, int]] | None:
    if mainboard[row, col] == '.':
        return None
    
    queue = {(row, col)}
    visited = set()
    while any(queue):
        new_queue = set()
        visited |= queue
        for row, col in queue:
            for outgoing, incoming, target in [
                ('right', 'left', (row, col + 1)),
                ('left', 'right', (row, col - 1)),
                ('top', 'bot', (row - 1, col)),
                ('bot', 'top', (row + 1, col))
            ]:
                if is_blocked(mainboard, row, col, outgoing):
                    continue
                if is_open(mainboard, row, col, outgoing) and target not in visited:
                    if is_open(mainboard, *target, incoming):
                        new_queue.add(target)
                    else:
                        raise Exception("Mainboard is invalid.")
                if mainboard[*target] == '.':
                    return
        queue = new_queue
    return visited

def is_full_circuit(mainboard:Mainboard) -> bool:
    if np.any(mainboard == '.'):
        return False

    traces = np.where(mainboard != '#')
    row = traces[0][0]
    col = traces[1][0]
    circuit = determine_circuit(mainboard, row, col)

    return len(circuit) == len(traces[0])

def repair(damaged_mainboard:Mainboard,
           queue:set[tuple[int, int]]=None) -> Mainboard:
    # Do a partial repair first; we don't need to consider rollbacks for this.
    mainboard = repair_partial(damaged_mainboard, queue)

    damaged = (mainboard == ".")
    if not np.any(damaged):
        return mainboard
    
    row, col = int(np.where(damaged)[0][0]), int(np.where(damaged)[1][0])
    for trace in  determine_repair(mainboard, row, col):
        try:
            mainboard[row, col] = trace
            return repair(mainboard, {(row, col)})
        except Exception as e:
            continue

    raise Exception(f"No valid trace found for {row, col}.")
    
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

    full_mainboard = repair(damaged_mainboard)
    print("(Part 2) The printing time is",
          f" {determine_printing_time(full_mainboard)} microseconds.")

if __name__ == "__main__":
    sys.exit(main())