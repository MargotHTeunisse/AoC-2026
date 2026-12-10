import sys

import numpy as np

Coordinate = tuple[int, int]
Region = np.typing.ArrayLike

def read_regions(filename:str)  -> list[Region]:
    regions = [[]]
    with open(filename) as file:
        for line in file:
            row = line.strip("\n")
            if len(row) == 0:
                regions[-1] = np.array(regions[-1])
                regions.append([])
            else:
                regions[-1].append([char for char in row])
        regions[-1] = np.array(regions[-1])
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

def find_shelter_broadcast_mode(region:Region):
    queue = {tuple(coord
                   for coord in find_robots(region))}
    visited = set()
    path_length = 0
    while any(queue):
        new_queue = set()
        visited |= queue
        for robot_locations in queue:
            if all([region[i][j] == 'S' for (i, j) in robot_locations]):
                return path_length
            else:
                for instruction in ['U', 'D', 'L', 'R']:
                    new_robot_locations = tuple(move_robot(region, i, j, 1, instruction)
                                            for (i, j) in robot_locations)
                    if not new_robot_locations in visited:
                        new_queue.add(new_robot_locations)
        path_length += 1
        queue = new_queue

    raise Exception("One or more robots could not find a shelter.")

def move_robot(region:str, i:int, j:int, distance:int, instruction:str):
    match instruction:
        case 'U': 
            sightline = list(region[i-1::-1, j][:distance])
            if '#' in sightline:
                return (i-sightline.index('#'), j)
            else:
                return (i-distance, j)
        case 'D':
            sightline = list(region[i+1:, j][:distance])
            if '#' in sightline:
                return (i+sightline.index('#'), j)
            else:
                return (i+distance, j)
        case 'L':
            sightline = list(region[i, j-1::-1][:distance])
            if '#' in sightline:
                return (i, j - sightline.index('#'))
            else:
                return (i, j-distance)
        case 'R':
            sightline = list(region[i, j+1:][:distance])
            if region[i, j+1] == '#':
                return (i, j + sightline.index('#'))
            else:
                return (i, j+distance)
        case _:
            raise Exception(f"Instruction '{instruction}' is invalid.")

def main():
    region_data = read_regions("day10/data/input.txt")

    part1_result = 1
    for region in region_data:
        part1_result *= sum([find_shelter(region, robot_location)
                             for robot_location in find_robots(region)])
    print(
    f"(Part 1) The product of the minimum instructions for each region is {part1_result}.")

if __name__ == "__main__":
    sys.exit(main())