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

    @pytest.mark.parametrize("room,source,target,expected", [
        ('T', 'L', 'U', 9),
        ('T', 'L', 'R', 7),
        ('T', 'L', 'D', 5),
        ('T', 'U', 'D', 7),
        ('T', 'D', 'R', 5),
        ('t', 'L', 'D', 5),
        ('t', 'U', 'R', 5),
        ('2', 'L', 'U', 5),
        ('2', 'D', 'R', 5)
    ])
    def test_can_determine_shortest_path_in_mundane_mode(self, room:str, source:str, target:str,
                                                         expected:int):
        room_data = day12.read_room_data("day12/data/test_data.txt")

        shortest_paths: dict[tuple[int, int]:int] = \
            day12.find_shortest_paths(room_data, room=room,
                                                  recursive_expansions=0,
                                                 source=source, target=target)

        assert shortest_paths.pop((2, 2)) == expected

    @pytest.mark.parametrize("room,source,target", [
        ('t', 'L', 'U'),
        ('t', 'D', 'R'),
        ('9', 'U', 'R'),
        ('9', 'U', 'D'),
        ('9', 'U', 'L'),
        ('9', 'R', 'L'),
        ('9', 'R', 'D'),
        ('2', 'L', 'D'),
        ('2', 'U', 'R'),
    ])
    def test_cannot_determine_shortest_path_if_blocked(self, room:str, source:str, target:str):
        room_data = day12.read_room_data("day12/data/test_data.txt")

        shortest_paths: dict[tuple[int, int]:int] = \
            day12.find_shortest_paths(room_data, room='t',
                                                  recursive_expansions=0,
                                                 source='L', target='U')

        assert shortest_paths == {}

    @pytest.mark.parametrize("recursive_expansions,expected", [
        (1, 40),
        (8, 19472200)
    ])
    def test_can_determine_shortest_path_in_recursive_mode(self,
                                    recursive_expansions:int,
                                    expected:int):
        room_data = day12.read_room_data("day12/data/test_data.txt")

        shortest_path = day12.find_shortest_paths(room_data, room='T',
                            recursive_expansions=recursive_expansions,
                                                 source='L', target='R')

        assert shortest_path == expected

