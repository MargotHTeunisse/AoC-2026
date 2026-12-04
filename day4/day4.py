import numpy as np
import sys

def get_print_instructions(barcode:str) -> str:
    for period in range(1, len(barcode) + 1):
        instructions = ""
        valid = True
        for i in range(period):
            colors = {c for c in barcode[i::period] if c != '?'}
            if len(colors) > 1:
                valid = False
                break
            instructions += (colors.pop() if len(colors) == 1 else '.')
        if valid:
            return instructions

def main():
    barcodes = [line.strip("\n") for line in open("day4/data/input.txt")]

    part1_result = sum([len(get_print_instructions(bc)) for bc in barcodes])
    print(f"(Part 1) Total length of instructions: {part1_result}")

if __name__ == "__main__":
    sys.exit(main())