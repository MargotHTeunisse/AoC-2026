import sys

import numpy as np
import re

Room = np.typing.ArrayLike

def read_room_data(filename:str):
    room_data = {}
    pattern = re.compile('Room "(.)":')
    with open(filename) as file:
        for line in file:
            match = pattern.match(line)
            if match:
                room = match.groups()[0]
                room_data[room] = {'mundane': np.zeros((5, 5)),
                                    'recursive': np.zeros((5, 5))} 
    return room_data


def find_shortest_path(room_data:dict[str, dict[str, Room]], room:str,
                       recursive_expansions:int,
                       source:str, target:str) -> (int | None):
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())