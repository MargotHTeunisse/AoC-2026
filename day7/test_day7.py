import day7

import pytest

class TestDay7:
    def test_can_read_instructions(self):
        instructions = day7.read_instructions("day7/data/stub.txt")

        assert instructions == ["A is at 10606,13707",
                            "SHOVEL is +17,-161 from A"]

    @pytest.mark.parametrize("coordinate_name,expected", [
                             ("A", 0),
                             ("H", 4)
                             ])
    def test_can_locate_instruction_index_for_coordinate(self, coordinate_name:str, expected:int):
        instructions = day7.read_instructions("day7/data/test_data.txt")

        index, _ = next(day7.locate_instructions(instructions, coordinate_name))

        assert index == expected

    @pytest.mark.parametrize("coordinate_name,expected", [
                             ("A", "A is at 10606,13707"),
                             ("H", "H is -0,+0 from G")
                             ])
    def test_can_locate_instruction_for_coordinate(self, coordinate_name:str, expected:int):
        instructions = day7.read_instructions("day7/data/test_data.txt")

        _, instruction = next(day7.locate_instructions(instructions, coordinate_name))

        assert instruction == expected

    def test_instruction_is_not_removed_after_locating(self):
        instructions = day7.read_instructions("day7/data/test_data.txt")

        day7.locate_instructions(instructions, "H")

        assert "G is +0,-0 from H" in instructions

    def test_instructions_are_not_altered_after_finding_coordinate(self):
        instructions = day7.read_instructions("day7/data/test_data.txt")
        expected_number_of_instructions = len(instructions)

        day7.find_coordinate(instructions, "SHOVEL")

        assert len(instructions) == expected_number_of_instructions

    @pytest.mark.parametrize("instruction,coordinate_name,expected", [
        ("A is between B and C","B", "B is twice as far from C as A"),
        ("A is -1,+1 from B","B","B is +1,-1 from A")
    ])
    def test_can_reformulate_instruction_for_different_coordinate(self, instruction:str, 
                                                                  coordinate_name:str,
                                                                  expected:str):
        reformulated_instruction:str = day7.reformulate(instruction, coordinate_name)

        assert reformulated_instruction == expected

    @pytest.mark.parametrize("coordinate_name,expected", [
        ("A", (10606,13707)),
        ("SHOVEL", (10185,13797))
    ])
    def test_can_find_coordinate(self, coordinate_name:str, expected:day7.Coordinate):
        instructions = day7.read_instructions("day7/data/test_data.txt")

        location: day7.Coordinate = day7.find_coordinate(instructions, coordinate_name)

        assert location == expected

    def test_can_find_coordinate_with_reformulating(self):
        instructions = day7.read_instructions("day7/data/test_twice_as_far.txt")

        location:day7.Coordinate = day7.find_coordinate(instructions, "C")

        assert location == (-1, -1)

    def test_can_find_alternative_route_if_dead_end_is_reached(self):
        instructions = day7.read_instructions("day7/data/test_dead_end.txt")

        location:day7.Coordinate = day7.find_coordinate(instructions, "X")

        assert location == (0, 0)

    @pytest.mark.parametrize("coordinate_name,expected", [
        ("B", (-6, 0)),
        ("C", (6, 0)),
        ("E", (10, 0))
    ])
    def test_can_solve_linear_equations(self, coordinate_name:str, 
                                        expected:day7.Coordinate):
        instructions = day7.read_instructions("day7/data/test_equations.txt")

        location:day7.Coordinate = day7.solve_equations(instructions, coordinate_name)

        assert location == expected

    @pytest.mark.parametrize("coordinate_name,expected", [
        ("B", (-6, 0)),
        ("C", (6, 0)),
        ("E", (10, 0))
    ])
    def test_can_find_coordinate_for_linear_equations(self, coordinate_name:str, 
                                        expected:day7.Coordinate):
        instructions = day7.read_instructions("day7/data/test_equations.txt")

        location:day7.Coordinate = day7.find_coordinate(instructions, coordinate_name)

        assert location == expected