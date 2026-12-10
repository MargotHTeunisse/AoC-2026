import day10

import numpy as np

import pytest

class TestDay10:
    def test_can_read_out_correct_number_of_regions(self):
        regions: list[np.typing.ArrayLike] = day10.read_regions(
            "day10/data/test_data.txt")

        assert len(regions) == 3

    @pytest.mark.parametrize("robot_location,expected", [
        ((1, 1), 8),
        ((1, 7), 8),
        ((1, 13), 12)
    ])
    def test_can_find_shortest_path_to_shelter(self, robot_location:tuple[int, int],
                                               expected:int):
        region = day10.read_regions("day10/data/test_data.txt")[0]

        shortest_path = day10.find_shelter(region, robot_location)

        assert shortest_path == expected
