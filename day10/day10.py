import sys

import numpy as np

Coordinate = tuple[int, int]
Region = list[list[str]]

def read_regions(filename:str)  -> list[Region]:
    regions = [[]]
    with open(filename) as file:
        for line in file:
            row = line.strip("\n")
            if len(row) == 0:
                regions.append([])
            else:
                regions[-1].append([char for char in row])
    return regions

def find_robots(region:Region):
    return {(i, j) for i in range(len(region))
            for j in range(len(region[0]))
            if region[i][j] == '@'}

def find_shelter(region:Region,
                 robot_location:Coordinate) -> int:
    queue = {robot_location}
    visited = set()
    path_length = 0
    while any(queue):
        new_queue = set()
        visited |= queue
        for (i, j) in queue:
            if region[i][j] == 'S':
                return path_length
            else:
                new_queue |= {(p, q) for (p, q) in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
                              if region[p][q] != '#' and (p, q) not in visited}
        path_length += 1
        queue = new_queue

    raise Exception("No shelter could be found.")

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())