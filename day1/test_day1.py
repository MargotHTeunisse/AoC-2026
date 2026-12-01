import day1

class TestDayOne:
    def test_can_read_integers_from_file(self):
        data: list[int] = day1.read_data("day1/data/test_data.txt")

        assert data[:3] == [57, 57, 55]

    def test_can_find_three_most_common_ids(self):
        data: list[int] = day1.read_data("day1/data/test_data.txt")

        three_most_common_ids = day1.find_three_most_common_ids(data)

        assert three_most_common_ids == {76, 57, 43}