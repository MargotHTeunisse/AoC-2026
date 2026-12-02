import day2

import pytest

class TestDay2:                                 
    @pytest.mark.parametrize("program, expected", [
        ("o", 1),
        ("y", 2),
        ("g", 3),
        ("b", 4),
        ("v", 5),
        ("r", 6),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35)
    ])
    def test_travels_correct_distance(self, program:str, expected:int):
        distance = day2.travel_waypoints(program)

        assert distance == expected