import numpy as  np
import sys

def read_data(filename:str) -> list[int]:
    data = []
    with open(filename, "r") as file:
        for line in file:
            data.append(int(line))
    return data
        

def find_most_common_ids(data: list[int]) -> list[int]:
    unique_ids, counts = np.unique(data, return_counts=True)

    most_common_ids = unique_ids[np.argsort(counts, descending=True)]

    return most_common_ids

def main():
    filename = "day1/data/input.txt"
    data = read_data(filename)

    result_part_one: int = np.prod(find_most_common_ids(data)[:3])
    print(f"(Part 1) The product of the three most common ids is {result_part_one}.")

    result_part_two: int = np.prod(find_most_common_ids(data)[-3:])
    print(f"(Part 2) The product of the three least common ids is {result_part_two}.")

if __name__ == "__main__":
    sys.exit(main())