import day8

class TestDay8:
    def test_can_read_data(self):
        seed, start, length = day8.read("day8/data/test_data.txt")

        assert (seed, start, length) == ("abcde", 60, 8)

        
    def test_can_generate_password(self):
        seed = "abcde"
        start = 60
        length = 8

        password = day8.generate_password(seed, start, length)

        assert password == "dceacbed"