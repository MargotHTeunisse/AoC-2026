import day3

import pytest

class TestDay3:
    @pytest.mark.parametrize("filename, expected", [
        ("one_square_ex1", {(0,0), (0, 4), (4, 0), (4, 4)}),
        ("one_square_ex2", {(0, 1), (0, 4), (3, 1), (3, 4)}),
        ("five_squares", {(0, 0), (0, 2), (0, 4),
                          (2, 0), (2, 2), (2, 4),
                          (4, 0), (4, 2), (4, 4)})
    ])
    def test_can_read_tree_coordinates(self, filename:str, expected:set[day3.Coordinate]):
        tree_coords = day3.read_tree_coordinates(f"day3/data/examples/{filename}.txt")

        assert tree_coords == expected

    @pytest.mark.parametrize("filename, expected", [
        ("one_square_ex1", {(0, 0, 4)}),
        ("one_square_ex2", {(0, 1, 3)}),
        ("one_square_ex4", {(1, 1, 3)}),
        ("two_squares_ex1", {(0, 0, 3), (1, 1, 1)})
    ])
    def test_can_find_squares(self, filename:str, expected:set[day3.Square]):
        tree_coords = day3.read_tree_coordinates(f"day3/data/examples/{filename}.txt")

        squares = day3.find_squares(tree_coords)

        assert squares == expected

    def test_can_find_rotated_squares(self):
        tree_coords = day3.read_tree_coordinates(f"day3/data/examples/one_square_rot_ex1.txt")

        rotated_squares = day3.find_rotated_squares(tree_coords)

        assert rotated_squares == {(0, 0, 4, 1)}