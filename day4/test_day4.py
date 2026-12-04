import day4

import pytest

class TestDay4:
    def test_can_read_data_as_single_barcode(self):
        filename = "day4/data/test_data.txt"

        barcode = day4.read_single_barcode(filename)

        assert barcode == "rgbrgbrgbr?rv"

    @pytest.mark.parametrize("barcode,expected", [
        ("rgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1)
    ])
    def test_can_print_barcodes_with_minimal_instructions(self, barcode:str, expected:int):
        instructions = day4.get_print_instructions(barcode)

        assert len(instructions) == expected