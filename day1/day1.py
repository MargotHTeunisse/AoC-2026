import numpy as  np

def read_data(filename:str) -> list[int]:
    data = []
    with open(filename, "r") as file:
        for line in file:
            data.append(int(line))
    return data
        

def find_three_most_common_ids(data: list[int]) -> set[int]:
    unique_ids, counts = np.unique(data, return_counts=True)

    most_common_ids = unique_ids[np.argsort(counts, descending=True)]

    return set(most_common_ids[:3])