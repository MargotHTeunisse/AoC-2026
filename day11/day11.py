import sys

def read_instructions(filename:str) -> list[str]:
    return [line.strip("\n") for line in open(filename)]

def process(accumulator_instructions:list[str], item_number:int) -> int:
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())