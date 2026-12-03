import sys

Coordinate = tuple[int, int]
Square = tuple[int, int, int]
RotatedSquare = tuple[int, int, int, int]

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

def find_rotated_squares(coordinates:set[Coordinate]) -> set[RotatedSquare]:
    max_height = max({coord[0] for coord in coordinates})
    max_width = max({coord[1] for coord in coordinates})
    max_size = min(max_height, max_width)

    rotated_squares = set()
    for size in range(1, max_size+1):
        for rotation in range(size):
            if (0, rotation) not in coordinates:
                continue
            if (rotation, size) not in coordinates: 
                continue
            if (size-rotation, 0) not in coordinates:
                continue
            if (size, size-rotation) not in coordinates:
                continue
            rotated_squares.add((0, 0, size, rotation))
    return rotated_squares


def main():
    tree_coords = read_tree_coordinates("day3/data/input.txt")

    squares = find_squares(tree_coords)
    print(f"(Part 1) Number of squares found: {len(squares)}")

if __name__ == "__main__":
    sys.exit(main())