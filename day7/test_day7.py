import day7

class TestDay7:
    def test_can_read_instructions(self):
        instructions = day7.read_instructions("day7/data/stub.txt")

        assert instructions == ["A is at 10606,13707",
                            "SHOVEL is +17,-161 from A"]

    def test_can_locate_instruction_for_coordinate(self):
        instructions = day7.read_instructions("day7/data/test_data.txt")

        instruction:str = day7.locate_instruction(instructions, "A")

        assert instruction == "A is at 10606,13707"

    def test_can_find_shovel(self):
        instructions = day7.read_instructions("day7/data/test_data.txt")

        shovel_location: day7.Coordinate = day7.find_coordinate(instructions, "SHOVEL")

        assert shovel_location == (10185,13797)