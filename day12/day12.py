import sys

import numpy as np

Room = np.typing.ArrayLike

def read_room_data(filename:str):
    pass

def find_shortest_path(room_data:dict[str, dict[str, Room]], room:str,
                       recursive_expansions:int,
                       source:str, target:str) -> (int | None):
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())