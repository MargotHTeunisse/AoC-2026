import sys

def read(filename:str) -> tuple[str, int, int]:
    file = open(filename)
    seed = file.readline().strip("\n").split(":")[1].lstrip(" ")
    start = int(file.readline().strip("\n").split(":")[1])
    length = int(file.readline().strip("\n").split(":")[1])
    file.close()
    return (seed, start, length)

def extend(seed:str, step:int, start_from_zero=False):
    if start_from_zero:
        return seed + seed[0:step][::-1]
    else:
        return seed + seed[step-1:2*step-1][::-1]

def generate_password(seed:str, start:int, length:int) -> str:
    extended_seed = seed
    step = 1
    while len(extended_seed) < start+length:
        extended_seed = extend(extended_seed, step)
        step += 1
    return extended_seed[start-1:start-1+length]

def main():
    seed, start, length = read("day8/data/input.txt")

    password = generate_password(seed, start, length)
    print(f"(Part 1) The password is {password}.")

if __name__ == "__main__":
    sys.exit(main())