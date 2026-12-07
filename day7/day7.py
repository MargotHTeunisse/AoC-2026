import sys
import re
import numpy as np

Coordinate = tuple[int, int]

location_pattern = re.compile("([^\\s]+) is at (-?\\d+),(-?\\d+)")
offset_pattern = re.compile("([^\\s]+) is ([+-]\\d+),([+-]\\d+) from ([^\\s]+)")
between_pattern = re.compile("([^\\s]+) is between ([^\\s]+) and ([^\\s]+)")
twice_as_far_pattern = re.compile("([^\\s]+) is twice as far from ([^\\s]+) as ([^\\s]+)")

def read_instructions(filename:str) -> list[str]:
    return [line.strip("\n") for line in open(filename)]

def locate_instructions(instructions:list[str], coordinate_name:str):
    for index, line in enumerate(instructions):
        reformulated_instruction = reformulate(line, coordinate_name)
        if reformulated_instruction != None:
            yield index, reformulated_instruction

def reformulate(instruction:str, coordinate_name:str):
    match = location_pattern.match(instruction)
    if match:
        if match.groups()[0] == coordinate_name:
            return instruction
        return

    match = offset_pattern.match(instruction)
    if match:
        groups = match.groups()
        if groups[0] == coordinate_name:
            return instruction
        if groups[3] == coordinate_name:
            reversed_x_offset = ('+' if groups[1][0] == '-' else '-') + groups[1][1:]
            reversed_y_offset = ('+' if groups[2][0] == '-' else '-') + groups[2][1:]
            return f"{groups[3]} is {reversed_x_offset},{reversed_y_offset} from {groups[0]}"
        return

    match = between_pattern.match(instruction)
    if match:
        groups = match.groups()
        if groups[0] == coordinate_name:
            return instruction
        if groups[1] == coordinate_name:
            return f"{coordinate_name} is twice as far from {groups[2]} as {groups[0]}"
        if groups[2] == coordinate_name:
            return f"{coordinate_name} is twice as far from {groups[1]} as {groups[0]}"
        return

    raise Exception(f"No match found for instruction '{instruction}'.")

def find_coordinate(instructions:list[str], coordinate_name:str,
                    constraints:list[str]=[]) -> Coordinate:
    for index, instruction in locate_instructions(instructions, coordinate_name):
        print(instruction)
        new_instructions = instructions.copy()
        new_constraints = constraints + [new_instructions.pop(index),]

        match = location_pattern.match(instruction)
        if match:
            _, x, y = match.groups()
            return (int(x), int(y))

        match = offset_pattern.match(instruction)
        if match:
            _, x_offset, y_offset, origin = match.groups()
            try:
                x, y = find_coordinate(new_instructions, origin, new_constraints)
                return (x + int(x_offset), y + int(y_offset))
            except Exception as e:
                print(e)
                continue

        match = between_pattern.match(instruction)
        if match:
            try:
                x1, y1 = find_coordinate(new_instructions, match.groups()[1], new_constraints)
                x2, y2 = find_coordinate(new_instructions, match.groups()[2], new_constraints)
                return ((x1+x2)/2, (y1+y2)/2)
            except Exception as e:
                print(e)
                continue

        match = twice_as_far_pattern.match(instruction)
        if match:
            try:
                x1, y1 = find_coordinate(new_instructions, match.groups()[1], new_constraints)
                x2, y2 = find_coordinate(new_instructions, match.groups()[2], new_constraints)
                return ((x1+2*(x2-x1)), (y1+2*(y2-y1)))
            except Exception as e:
                print(e)
                continue

    # If a dead end is reached, try solving the linear equations.
    try:
        return solve_equations(instructions, coordinate_name)
    except:
        raise Exception (f"Could not resolve coordinate {coordinate_name}")

def convert_to_equations(instructions:list[str]):
    coefficients = {}
    b = []
    for index, instruction in enumerate(instructions):
        match = location_pattern.match(instruction)
        if match:
            groups = match.groups()
            if not groups[0] in coefficients:
                coefficients[groups[0]] = [0]*index
            for var in coefficients:
                if var == groups[0]:
                    coefficients[var].append(1,)
                else:
                    coefficients[var].append(0,)
            b.append((int(groups[1]), int(groups[2])))

        match = between_pattern.match(instruction)
        if match:
            groups = match.groups()
            for var in groups:
                if not var in coefficients:
                    coefficients[var] = [0]*index
            for var in coefficients:
                if var == groups[0]:
                    coefficients[var].append(2)
                elif var == groups[1] or var == groups[2]:
                    coefficients[var].append(-1)
                else:
                    coefficients[var].append(0)
            b.append((0, 0))
    return (coefficients, b)

def solve_equations(instructions, coordinate_name):
    coefficients, b= convert_to_equations(instructions)
    variables = [var for var in coefficients]
    solution = np.linalg.solve(np.array([coefficients[var] for var in coefficients]).T,
                               np.array(b))
    x, y = solution[variables.index(coordinate_name)]
    return (int(x), int(y))

def main():
    instructions = read_instructions("day7/data/input.txt")

    print(f"(Part 1) The shovel is at {find_coordinate(instructions, "SHOVEL")}.")

    print(f"(Part 2) The coordinate of X is {find_coordinate(instructions, "X")}.")

if __name__ == "__main__":
    sys.exit(main())