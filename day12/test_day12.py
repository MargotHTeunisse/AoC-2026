import day12

import pytest

class TestDay12:
    @pytest.mark.parametrize("room,mode", [
        (room, mode) for room in ('T', 't', '9', '2')
        for mode in ('mundane', 'recursive')
    ])
    def test_can_read_out_room_layouts(self, room:str, mode:str):
        room_data: dict[str, dict[str, day12.Room]] = day12.read_room_data("day12/data/test_data.txt")

        assert room_data[room][mode].shape == (5, 5)

    def test_can_determine_shortest_path_in_mundane_mode(self):
        room_data = day12.read_room_data("day12/data/test_data.txt")

        shortest_path = day12.find_shortest_path(room_data, room='T',
                                                  recursive_expansions=0,
                                                 source='L', target='U')

        assert shortest_path == 9

    def test_cannot_determine_shortest_path_if_blocked(self):
        room_data = day12.read_room_data("day12/data/test_data.txt")

        shortest_path = day12.find_shortest_path(room_data, room='t',
                                                  recursive_expansions=0,
                                                 source='L', target='U')

        assert shortest_path == None

    def test_can_determine_shortest_path_in_recursive_mode(self):
        room_data = day12.read_room_data("day12/data/test_data.txt")

        shortest_path = day12.find_shortest_path(room_data, room='T',
                                                 recursive_expansions=8,
                                                 source='L', target='R')

        assert shortest_path == 19472200

