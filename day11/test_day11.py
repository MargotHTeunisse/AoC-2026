import day11

class TestDay11:
    def test_can_read_accumulator_instructions(self):
        instructions: list[str] = day11.read_instructions("day11/data/test_data.txt")

        assert instructions[0] == "acc = acc + 48 if acc < 460"

    def test_reads_all_instructions(self):
        instructions: list[str] = day11.read_instructions("day11/data/test_data.txt")

        assert len(instructions) == 12

    def test_can_process_accumulator_instructions(self):
        instructions: list[str] = day11.read_instructions("day11/data/test_data.txt")

        location_id = day11.process(instructions, 2026)

        assert location_id == 3545