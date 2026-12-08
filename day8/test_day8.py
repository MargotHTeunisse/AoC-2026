import day8

import pytest

class TestDay8:
    def test_can_read_data(self):
        seed, start, length = day8.read("day8/data/test_data.txt")

        assert (seed, start, length) == ("abcde", 60, 8)

    @pytest.mark.parametrize("step,seed,expected", [
        (1, "abcde", "abcdea"),
        (2, "abcdea", "abcdeacb"),
        (3, "abcdeacb", "abcdeacbedc")
    ])
    def test_can_extend_seed(self, step:int, seed:str, expected:str):
        extended_seed = day8.extend(seed, step)

        assert extended_seed == expected

    def test_can_extend_seed_from_zero(self):
        seed = "cdeacb"

        extended_seed = day8.extend(seed, 3, start_from_zero=True)

        assert extended_seed == "cdeacbedc"

    @pytest.mark.parametrize("target_length,expected", [
        (5, 0),
        (6, 1),
        (10, 3),
        (41, 8),
        (68, 11)
    ])
    def test_can_determine_steps_needed_to_exceed_length(self, target_length:int,
                                                         expected:int):
        steps_needed:int = day8.steps_to_exceed_length(5, target_length)

        assert steps_needed == expected

    def test_can_find_location_of_reversed_password(self):
        reversed_password_location = day8.find_reversed_password(5, 60, 8)

        assert reversed_password_location == ((10, 1), (15, 7))

    @pytest.mark.parametrize("start,length,expected", [
        (60,8,"dceacbed"),
        (36,6,"accdeb")
    ])
    def test_can_generate_password(self, start:int, length:int, expected:str):
        seed = "abcde"

        password = day8.generate_password(seed, start, length)

        assert password == expected

    def test_can_generate_password_for_long_string(self):
        seed = "abcde"
        start = int(1e14+60)
        length = 8

        password = day8.generate_password(seed, start, length)

        assert password == "edebcaac"