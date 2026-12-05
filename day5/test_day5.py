import day5

import pytest

class TestDay5:
    @pytest.mark.parametrize("button_presses, expected", [
        ("", 0),
        ("[5]", 5),
        ("[5][5]", 55),
        ("[2][*5]", 10),
        ("[10][/2]", 5),
        ("[123][oct]", 173),
        ("[173][oct]", 255),
        ("[101][1->8]", 808),
        ("[bksp]", 0),
        ("[51][bksp]", 5),
        ("[2][bksp]", 0),
        ("[8192][*2]", 8192),
        ("[9999][9]", 9999),
        ("[4096][oct]", 4096)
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

    def test_finds_possible_results_for_max_three_buttons(self):
        buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"

        possible_results = day5.find_possible_results_max_three(buttons)

        assert possible_results == {0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40,
                                    49, 81, 89, 99, 119, 121, 143,
                                    729, 819, 891, 999}

    def test_find_possible_results_for_arbitrary_buttons(self):
        buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"

        possible_results = day5.find_possible_results(buttons)

        assert sum(possible_results) == 35332647

