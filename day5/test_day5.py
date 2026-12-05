import day5

import pytest

class TestDay5:
    @pytest.mark.parametrize("button_presses, expected", [
        ("", 0),
        ("[5]", 5),
        ("[2][*5]", 10),
        ("[10][/2]", 5),
        ("[123][oct]", 173),
        ("[173][oct]", 255),
        ("[101][1 -> 8]", 808),
        ("[bksp]", 0),
        ("[51] [bksp]", 5)
    ])
    def test_can_process_button_presses(self, button_presses:str, expected:int):
        result: int = day5.process_button_presses(button_presses)

        assert result == expected

    def test_can_generate_max_three_button_combinations(self):
        buttons = ["[A]", "[B]"]

        sequences = {button_presses 
                     for button_presses in day5.generate_max_three_button_combinations(buttons)}

        assert sequences  == {"", "[A]", "[B]",
                              "[A][A]", "[A][B]", "[B][A]", "[B][B]",
                              "[A][A][A]",  "[A][A][B]", "[A][B][A]", "[B][A][A]",
                              "[A][B][B]", "[B][A][B]", "[B][B][A]", "[B][B][B]"}
