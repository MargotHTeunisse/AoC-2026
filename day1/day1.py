def read_data(filename:str) -> list[int]:
    data = []
    with open(filename, "r") as file:
        for line in file:
            data.append(int(line))
    return data
        

def find_three_most_common_ids(data: list[int]) -> set[int]:
    pass