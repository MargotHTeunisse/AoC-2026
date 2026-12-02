import day2

import pytest

class TestDay2:
    @pytest.mark.parametrize("program, expected", [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35)
    ])
    def test_travels_correct_distance(self, program:str, expected:int):
        distance = day2.travel_waypoints(program)

        assert distance == expected