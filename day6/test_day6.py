import day6

class TestDay6:
    def test_can_read_lights_data(self):
        lights_data = day6.read_lights_data("day6/data/test_data.txt")

        assert lights_data == {7:(8,), 6:(9, 8), 1:(4, 6), 5:(7, 6, 2), 9:(2, 4), 3:(1,), 8:(3,)}

    def test_can_find_center_light(self):
        lights_data = day6.read_lights_data("day6/data/test_data.txt")

        center_light = day6.find_center_light(lights_data)

        assert center_light == 6