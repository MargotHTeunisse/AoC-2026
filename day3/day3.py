Coordinate = tuple[int, int]
Square = tuple[int, int, int]

def read_tree_coordinates(filename:str) -> set[Coordinate]:
    coordinates = set()
    with open(filename) as file:
        for i, line in enumerate(file):
            coordinates = coordinates.union({(i, j)  
                                             for j, char in enumerate(line) if char == '#'})
    return coordinates

def find_squares(coordinates:set[Coordinate]) -> set[Square]:
    squares = set()

    while any(coordinates):
        (i, j) = sorted(coordinates)[0]
        coordinates.remove((i, j))
        
        for (m, n) in sorted(coordinates):
            if m > i:
                break
            size = n - j
            if (i+size, j) in coordinates and (i+size, n) in coordinates:
                squares.add((i, j, size))

    return squares
        