import day9

import pytest

class TestDay9:
    def test_can_read_out_mainboard_elements(self):
        # Test that I can iterate over the mainboard; the exact type does not matter.
        mainboard = day9.read_mainboard("day9/data/tiny_mainboard.txt")

        expected = ["F-7", "|#|", "L-J"]
        assert all([mainboard[i][j] == expected[i][j]
                    for i in range(3) for j in range(3)])

    def test_can_deduce_partial_mainboard_where_possible(self):
        damaged_mainboard = day9.read_mainboard("day9/data/damaged_mainboard_1.txt")

        partial_mainboard = day9.repair_where_possible(damaged_mainboard)

        expected = day9.read_mainboard("day9/data/repaired_mainboard_1.txt")
        assert all([partial_mainboard[i][j] == expected[i][j]
                    for i in range(6) for j in range(6)])

    @pytest.mark.parametrize("filename,expected", [
        ("tiny_mainboard", 50104),
        ("repaired_mainboard_2", 1853455)
    ])
    def test_can_determine_printing_time(self, filename:str, expected:int):
        mainboard = day9.read_mainboard(f"day9/data/{filename}.txt")

        printing_time = day9.determine_printing_time(mainboard)

        assert printing_time == expected