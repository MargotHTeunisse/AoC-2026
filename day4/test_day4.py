import day4

class TestDay4:
    def test_can_print_barcodes_with_minimal_instructions(self):
        barcode = "rgbrgbr"

        instructions = day4.get_print_instructions(barcode)

        assert len(instructions) == 3