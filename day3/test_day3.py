import day3

class TestDay3:
    def test_can_read_tree_coordinates(self):
        tree_coords = day3.read_tree_coordinates("day3/data/examples/one_square_ex1.txt")

        assert tree_coords == {(0,0), (0, 4), (4, 0), (4, 4)}

    def test_can_find_single_square(self):
        tree_coords = day3.read_tree_coordinates("day3/data/examples/one_square_ex1.txt")

        squares = day3.find_squares(tree_coords)

        assert squares == {(0, 0, 4, 4)}