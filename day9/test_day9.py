import day9
import numpy as np

import pytest

class TestDay9:
    def test_can_read_out_mainboard_elements(self):
        # Test that I can iterate over the mainboard; the exact type does not matter.
        mainboard = day9.read_mainboard("day9/data/tiny_mainboard.txt")

        expected = ["F-7", "|#|", "L-J"]
        assert all([mainboard[i][j] == expected[i][j]
                    for i in range(3) for j in range(3)])

    @pytest.mark.parametrize("row,col,expected", [
        (0, 0, {'F'}),
        (0, 1, {'7'}),
        (1, 0, {'L'}),
        (1, 1, {'J'})
    ])
    def test_can_determine_corner_repair_for_2_by_2(self, row:int, col:int, expected:str):
        mainboard: day9.Mainboard = np.tile(".", (2, 2))

        repair:str = day9.determine_repair(mainboard, row, col)

        assert repair == expected

    @pytest.mark.parametrize("elements,expected",
        [({(0, 1): top, (2, 1): bot}, {'|'}) for top in "|F7" for bot in "|JL"] +
        [({(1, 0): left, (1, 2): right}, {'|'}) for left in "|7J#" for right in "|FL#"] +
        [({(0, 1): top, (1, 0): left}, {'J'}) for top in "|F7" for left in "-FL"] + 
        [({(2, 1): bot, (1, 2): right}, {'J'}) for bot in "-F7#" for right in "|FL#"] + 
        [({(0, 1): top, (2, 1): bot}, {'-'}) for top in "-LJ#" for bot in "-F7#"] +
        [({(1, 0): left, (1, 2): right}, {'-'}) for left in "-FL" for right in "-7J"] +
        [({(0, 1): top, (1, 0): left}, {'F'}) for top in "-LJ#" for left in "|7J#"] + 
        [({(2, 1): bot, (1, 2): right}, {'F'}) for bot in "|LJ" for right in "-7J"] +
        [({(1, 0): left, (2, 1): bot}, {'7'}) for left in "-FL" for bot in "|JL"] +
        [({(1, 0): left, (2, 1): bot}, {'L'}) for left in "|7J#" for bot in "-F7#"] +
        [({(1, 2): right, (0, 1): top}, {'7'}) for right in "|FL#" for top in "-LJ#"] +
        [({(1, 2): right, (0, 1): top}, {'L'}) for right in "-7J" for top in "|F7"]
    )
    def test_can_determine_center_repair_for_3_by_3(self, 
                                             elements:dict[tuple[int, int]],
                                             expected:str):
        mainboard: day9.Mainboard = np.tile(".", (3, 3))
        for (i, j) in elements:
            mainboard[i][j] = elements[(i, j)]

        repair = day9.determine_repair(mainboard, 1, 1)

        assert repair == expected

    def test_can_return_multiple_repairs(self):
        mainboard: day9.Mainboard = np.tile(".", (3, 3))

        repair = day9.determine_repair(mainboard, 1, 1)

        assert repair == {'F', 'L', 'J', '7', '-', '|'}

    def test_no_valid_center_repair_for_conflicting_options(self):
        mainboard: day9.Mainboard = np.array([[".", "|", "."],
                                            ["-", ".", "-"],
                                            [".", ".", "."]])

        repair = day9.determine_repair(mainboard, 1, 1)

        assert repair == set()

    @pytest.mark.parametrize("elements,expected", [
        ({(0, 1):"F", (0, 3):"7"}, {"-"}),
        ({(0, 1):"F", (1, 2):"L"}, {"7"}),
        ({(1, 2):"|", (0, 3):"7"}, {"F"})
    ])
    def test_can_determine_top_edge_repair_for_2_by_5(self, 
                                                      elements:dict[tuple[int, int], str],
                                                      expected:str):
        mainboard = day9.Mainboard = np.tile(".", (2, 5))
        for i, j in elements:
            mainboard[i, j] = elements[(i, j)]

        repair:str = day9.determine_repair(mainboard, 0, 2)

        assert repair == expected

    def test_can_repair_3_by_3_edge(self):
        damaged_mainboard: day9.Mainboard = np.tile(".", (3, 3))
        damaged_mainboard[1, 1] = '#'

        repaired_mainboard = day9.repair_partial(damaged_mainboard)

        expected = day9.read_mainboard("day9/data/tiny_mainboard.txt")
        assert all([repaired_mainboard[i][j] == expected[i][j]
                    for i in range(3) for j in range(3)])

    def test_can_partially_repair_mainboard(self):
        damaged_mainboard = day9.read_mainboard("day9/data/damaged_mainboard_1.txt")

        partial_mainboard = day9.repair_partial(damaged_mainboard)

        expected = day9.read_mainboard("day9/data/partial_mainboard_1.txt")
        assert all([partial_mainboard[i][j] == expected[i][j]
                    for i in range(6) for j in range(6)])

    def test_reparation_does_not_affect_original_mainboard(self):
        damaged_mainboard = day9.read_mainboard("day9/data/damaged_mainboard_1.txt")
        expected = damaged_mainboard.copy()

        day9.repair_partial(damaged_mainboard)

        assert all([damaged_mainboard[i][j] == expected[i][j]
                    for i in range(len(damaged_mainboard))
                    for j in range(len(damaged_mainboard[0]))])

    @pytest.mark.parametrize("filename,expected", [
        ("tiny_mainboard", 50104),
        ("partial_mainboard_2", 1853455)
    ])
    def test_can_determine_printing_time(self, filename:str, expected:int):
        mainboard = day9.read_mainboard(f"day9/data/{filename}.txt")

        printing_time = day9.determine_printing_time(mainboard)

        assert printing_time == expected

    def test_can_identify_full_circuit(self):
        mainboard = day9.read_mainboard("day9/data/repaired_mainboard_1.txt")

        full_circuit = day9.determine_circuit(mainboard,
                                              row=0, col=0)

        assert len(full_circuit) == np.sum(mainboard != '#')

    def test_can_identify_damaged_circuit(self):
        damaged_mainboard = day9.read_mainboard("day9/data/damaged_mainboard_1.txt")

        circuit = day9.determine_circuit(damaged_mainboard,
                                         row=2, col=0)

        assert circuit == None

    def test_can_identify_fragmented_circuit(self):
        fragmented_mainboard = day9.read_mainboard("day9/data/fragmented_mainboard_1.txt")

        fragmented_circuit = day9.determine_circuit(fragmented_mainboard,
                                                    row=0, col=0)

        assert fragmented_circuit == {(0, 0), (0, 1), (0, 2),
                                      (1, 0), (1, 1), (1, 2)}

    @pytest.mark.parametrize("index", [1, 2])
    def test_can_fully_repair_mainboard(self, index:int):
        damaged_mainboard = day9.read_mainboard(
            f"day9/data/damaged_mainboard_{index}.txt")

        mainboard = day9.repair(damaged_mainboard)

        expected = day9.read_mainboard(
            f"day9/data/repaired_mainboard_{index}.txt")
        assert all([mainboard[i][j] == expected[i][j]
                    for i in range(len(damaged_mainboard))
                    for j in range(len(damaged_mainboard[0]))])