import sys

from typing import Iterable

Mainboard = Iterable[Iterable[str]]

def read_mainboard(filename:str) -> Mainboard:
    return [line.strip("\n") for line in open(filename)]

def repair_where_possible(mainboard:Mainboard) -> Mainboard:
    pass

def determine_printing_time(mainboard:Mainboard) -> int:
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main)