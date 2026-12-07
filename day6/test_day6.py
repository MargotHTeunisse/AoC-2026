import day6

import pytest

class TestDay6:
    def test_can_read_lights_data(self):
        lights_data = day6.read_lights_data("day6/data/test_data.txt")

        assert lights_data == {7:(8,), 6:(9, 8), 1:(4, 6), 5:(7, 6, 2), 9:(2, 4), 3:(1,), 8:(3,)}

    def test_can_convert_lights_data_to_edges(self):
        lights_data = day6.read_lights_data("day6/data/test_data.txt")

        edges = day6.convert_to_edges(lights_data)

        assert edges == {(7, 8), (6, 9), (6, 8), (1, 4), (1, 6),
                               (5, 7), (5, 6), (5, 2), (9, 2), (9, 4), (3, 1), (8, 3)}

    def test_can_find_distances_from_light(self):
        lights_data = day6.read_lights_data("day6/data/test_data.txt")

        distances = day6.find_distances_from_light(lights_data, 4)

        assert distances == {4:0, 9:1, 2:2, 1:1, 6:2, 5:3, 3:2, 8:3, 7:4}

    def test_can_find_corners(self):
        lights_data = day6.read_lights_data("day6/data/test_data.txt")

        corners = day6.find_corners(lights_data)

        assert corners == {4, 2, 3, 7}

    def test_can_find_center_light(self):
        lights_data = day6.read_lights_data("day6/data/test_data.txt")

        center_light = day6.find_center_light(lights_data)

        assert center_light == 6

    def test_can_draw_radius(self):
        coordinates = day6.draw_radius_around_center((0, 0), 2)
        
        assert coordinates == {(2, 0), (1, 1), (0, 2), (-1, 1), (-2, 0), (-1, -1), (0, -2), (1, -1)}

    def test_can_trilaterate_distance(self):
        lights_data = day6.read_lights_data("day6/data/test_data.txt")

        trilaterated_position = day6.trilaterate(lights_data, 7, (11, 20), (10, 22), (12, 20))

        assert trilaterated_position == (12, 22)
