import day10

import numpy as np

import pytest

class TestDay10:
    def test_can_read_out_correct_number_of_regions(self):
        regions: list[day10.Region] = day10.read_regions(
            "day10/data/test_data.txt")

        assert len(regions) == 3

    def test_can_find_robots_in_region(self):
        region = day10.read_regions("day10/data/test_data.txt")[0]

        robots: set[day10.Coordinate] = day10.find_robots(region)

        assert robots == {(1, 1), (1, 7), (1, 13)}

    @pytest.mark.parametrize("robot_location,expected", [
        ((1, 1), 8),
        ((1, 7), 8),
        ((1, 13), 12)
    ])
    def test_can_find_shortest_path_to_shelter(self, robot_location:day10.Coordinate,
                                               expected:int):
        region = day10.read_regions("day10/data/test_data.txt")[0]

        shortest_path = day10.find_shelter(region, robot_location)

        assert shortest_path == expected

    @pytest.mark.parametrize("region_index,expected", [
        (0, 21),
        (1, 16),
        (2, 34)
    ])
    def test_can_find_shortest_path_in_broadcast_mode(self, region_index:int, expected:int):
        region = day10.read_regions("day10/data/test_data.txt")[region_index]

        shortest_path = day10.find_shelter_broadcast_mode(region)

        assert shortest_path == expected
 