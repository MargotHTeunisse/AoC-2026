import numpy as np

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