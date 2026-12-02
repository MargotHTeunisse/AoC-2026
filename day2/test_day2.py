import day2

import pytest

class TestDay2:
    def test_can_read_program(self):
        program = day2.read("day2/data/test_data.txt")

        assert program == "roygbv"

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

    def test_can_rearrange_program(self):
        program = "vrvbvg"

        rearranged_program = day2.rearrange(program)

        assert rearranged_program == "rvvvbg"

    @pytest.mark.parametrize("program, expected", [
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103)
    ])
    def test_rearranged_program_has_optimal_distance(self, program:str, expected:int):
        rearranged_program = day2.rearrange(program)

        optimized_distance = day2.travel_waypoints(rearranged_program)
        assert optimized_distance == expected 