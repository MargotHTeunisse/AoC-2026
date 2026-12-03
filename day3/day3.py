Coordinate = tuple[int, int]

def read_tree_coordinates(filename:str) -> set[Coordinate]:
    coordinates = set()
    with open(filename) as file:
        for i, line in enumerate(file):
            coordinates = coordinates.union({(i, j)  
                                             for j, char in enumerate(line) if char == '#'})
    return coordinates

def find_squares(coordinates:set[Coordinate]):
    pass