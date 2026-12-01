import numpy as  np
import sys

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

def main():
    filename = "day1/data/input.txt"
    data = read_data(filename)

    result_part_one: int = np.prod([id for id in find_three_most_common_ids(data)])
    print(f"(Part 1) The product of the three most common ids is {result_part_one}.")

if __name__ == "__main__":
    sys.exit(main())