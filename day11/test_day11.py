import day11

import pytest

class TestDay11:
    def test_can_read_accumulator_instructions(self):
        instructions: list[str] = day11.read_instructions("day11/data/test_data.txt")

        assert instructions[0] == "acc = acc + 48 if acc < 460"

    def test_reads_all_instructions(self):
        instructions: list[str] = day11.read_instructions("day11/data/test_data.txt")

        assert len(instructions) == 12

    @pytest.mark.parametrize("starting_value,instruction,expected", [
        (11, "acc = acc + -3", 8),
        (8, "acc = 93 - acc", 85),
        (90, "acc = acc + 10 if acc < 100", 100),
        (100, "acc = acc + 10 if acc < 100", 100),
        (90, "acc = acc + 10 if acc > 90", 90),
        (100, "acc = acc + 10 if acc > 90", 110),
        (-100, "acc = acc + 10 if acc > -90", -100),
        (8, "acc = -93 - acc", -101)
    ])
    def test_accumulator_can_process_single_instruction(self,
                                                        starting_value:int,
                                                        instruction:str,
                                                        expected:int):
        acc = day11.Accumulator(starting_value)

        acc.process(instruction)

        assert acc.value == expected

    def test_can_process_accumulator_instructions(self):
        instructions: list[str] = day11.read_instructions("day11/data/test_data.txt")

        location_id = day11.accumulate(instructions, 2026)

        assert location_id == 3545

    @pytest.mark.parametrize("instruction,lower_bound,upper_bound,expected", [
        ("acc = acc + -3", 8, 8, [(11, 11)]),
        ("acc = 93 - acc", 85, 85, [(8, 8)]),
        ("acc = acc + 10 if acc < 100", 100, 100, [(90, 90), (100, 100)]),
        ("acc = acc + -10 if acc > 90", 90, 90, [(90, 90), (100, 100)]),
        ("acc = -93 - acc if acc > 0", -100, -100, [(-100, -100), (7, 7)]),
        ("acc = acc + -8 if acc > 1554", 1553, 1553, [(1553, 1553), (1561, 1561)]),
        ("acc = acc + -4 if acc < 7", 0, 10, [(4, 10)]),
        ("acc = acc + 3 if acc < 7", 0, 10, [(-3, 10)]),
        ("acc = acc + 4 if acc > -7", -10, 0, [(-10, -4)]),
        ("acc = acc + -3 if acc > -7", -10, 0, [(-10, 3)]),
        ("acc = 10 - acc if acc > 7", 0, 7, [(0, 10)]),
        ("acc = 10 - acc if acc > 7", 8, 10, []),
        ("acc = 10 - acc if acc < 7", 8, 10, [(0, 2), (8, 10)]),
        ("acc = 10 - acc if acc < 7", 0, 7, [(3, 7)]),
        ("acc = 10 - acc if acc < 7", 0, 10, [(0, 10)])
    ])
    def test_can_process_single_inverted_instruction(self, instruction:str,
                                                     lower_bound:int,
                                                     upper_bound:int,
                                                     expected:set[int]):
        item_numbers: list[tuple[int, int]] = day11.invert(
            instruction, lower_bound, upper_bound
        )

        assert item_numbers == expected

    @pytest.mark.parametrize("ranges,expected", [
        ([(1, 1), (2, 2), (3, 3), (5, 7)], [(1, 3), (5, 7)]),
        ([(-3, 7), (7, 10)], [(-3, 10)]),
        ([(0, 5), (0, 5)], [(0, 5)]),
        ([(0, 7), (3, 4)], [(0, 7)])
    ])
    def test_can_combine_ranges(self, ranges:list[tuple[int, int]],
                                expected:list[tuple[int, int]]):
        combined_ranges = day11.combine_ranges(ranges)
        
        assert combined_ranges == expected

    def test_can_process_inversed_accumulator_instructions(self):
        instructions: list[str] = day11.read_instructions("day11/data/test_data.txt")

        item_numbers = day11.inverse_accumulate(instructions, 2026)

        assert set(item_numbers) == {
            (412, 412), (415, 416), (421, 424), (429, 430), (433, 433), (438, 438),
            (441, 442), (447, 450), (455, 456), (459, 460), (463, 464), (469, 472),
            (477, 478), (481, 481), (486, 486), (489, 490), (495, 498), (503, 504),
            (507, 507)}

    def test_can_determine_number_of_location_ids(self):
        item_numbers = [
            (412, 412), (415, 416), (421, 424), (429, 430), (433, 433), (438, 438),
            (441, 442), (447, 450), (455, 456), (459, 460), (463, 464), (469, 472),
            (477, 478), (481, 481), (486, 486), (489, 490), (495, 498), (503, 504),
            (507, 507)
        ]

        num_ids:int = day11.determine_number_of_ids(item_numbers)

        assert num_ids == 40