import sys

import numpy as np
import re

Room = np.typing.ArrayLike

def read_room_data(filename:str):
    room_data = {}
    pattern = re.compile('Room "(.)":')
    current_room = None
    mode = None
    with open(filename) as file:
        for line in file:
            if line.strip("\n") == "":
                if mode != None and len(room_data[current_room][mode]) > 0:
                    room_data[current_room][mode] = \
                    np.array(room_data[current_room][mode])
                    mode = ('mundane' if mode == 'recursive' else None)
                continue
            match = pattern.match(line)
            if match:
                current_room = match.groups()[0]
                room_data[current_room] = {'mundane': [],
                                    'recursive': []}
                mode = 'recursive'
                continue
            room_data[current_room][mode].append([char for char in line.strip("\n")])
    if mode != None and len(room_data[current_room][mode]) > 0:
        room_data[current_room][mode] = \
            np.array(room_data[current_room][mode])
    return room_data

def find_shortest_paths(room_data:dict[str, dict[str, Room]], room:str,
                       recursive_expansions:int,
                       source:str, target:str) -> (int | None):
    if recursive_expansions == 0:
        return _find_shortest_path_mundane(
            room_data[room]['mundane'],
            source, target
        )
            

def _find_starting_point(layout:Room, source:str):
    match source:
        case 'L':
            return (list(layout[:, 0]).index('.'), 0)
        case 'R':
            return (list(layout[:, 0]).index('.'),
                              len(layout[0])-1)
        case 'U':
            return (0, list(layout[0]).index('.'))
        case 'D':
            return (len(layout) - 1,
                              list(layout[0]).index('.'))
        case _:
            raise Exception(f"Source '{source}' is invalid.")

def _find_shortest_path_mundane(layout:Room,
                                source:str,
                                target:str):
    paths = {}
    starting_point = _find_starting_point(layout, source)
    queue = {starting_point}
    path_length = 1
    visited = set()
    while any(queue):
        new_queue = set()
        visited |= queue
        for i, j in queue:
            if ((i == 0 and target == 'U')
                or (i == len(layout) - 1 and target == 'D')
                or (j == 0 and target == 'L')
                or (j == len(layout[0]) - 1 and target == 'R')):
                    key = ((starting_point[0] if source in ['L', 'R'] 
                              else starting_point[1]),
                            (i if target in ['L', 'R'] else j))
                    paths[key] = path_length
                    return paths
            neighbours = set()
            if i > 0:
                neighbours.add((i - 1, j))
            if i < len(layout) - 1:
                neighbours.add((i + 1, j))
            if j > 0:
                neighbours.add((i, j - 1))
            if j < len(layout[0]) - 1:
                neighbours.add((i, j + 1))
            new_queue |= {(p, q) for p, q in neighbours
                          if layout[p, q] != '#'
                          and (p, q) not in visited}
        queue = new_queue
        path_length += 1
    return paths

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())