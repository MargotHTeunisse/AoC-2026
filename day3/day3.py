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

    for no, (i, j) in enumerate(sorted(coordinates)):
        for (m, n) in sorted(coordinates)[no+1:]:
            if m > i:
                break
            size = n - j
            if (i+size, j) in coordinates and (i+size, n) in coordinates:
                squares.add((i, j, size))

    return squares

def find_rotated_squares(coordinates:set[Coordinate]) -> set[RotatedSquare]:
    rotated_squares = set()
    max_size = max({coord[0] for coord in coordinates})
    for (i, j) in coordinates:
        for size in range(1, max_size-i+1):
            for rotation in range(size):
                if (i+rotation, j-rotation+size) not in coordinates: 
                    continue
                if (i+size-rotation, j-rotation) not in coordinates:
                    continue
                if (i+size, j+size-2*rotation) not in coordinates:
                    continue
                rotated_squares.add((i, j-rotation, size, rotation))
    return rotated_squares


def main():
    tree_coords = read_tree_coordinates("day3/data/input.txt")

    squares = find_squares(tree_coords)
    print(f"(Part 1) Number of squares found: {len(squares)}")

    rotated_squares = find_rotated_squares(tree_coords)
    print(f"(Part 2) Number of squares found: {len(rotated_squares)}")

if __name__ == "__main__":
    sys.exit(main())