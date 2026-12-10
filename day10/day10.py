import sys

import numpy as np

Coordinate = tuple[int, int]

def read_regions(filename:str)  -> np.typing.ArrayLike:
    regions = [[]]
    with open(filename) as file:
        for line in file:
            row = line.strip("\n")
            if len(row) == 0:
                regions.append([])
            else:
                regions[-1].append([char for char in row])
    return regions

def find_shelter(region:np.typing.ArrayLike,
                 robot_locationD:Coordinate) -> int:
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())