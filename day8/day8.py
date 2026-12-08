import sys

def read(filename:str) -> tuple[str, int, int]:
    file = open(filename)
    seed = file.readline().strip("\n").split(":")[1].lstrip(" ")
    start = int(file.readline().strip("\n").split(":")[1])
    length = int(file.readline().strip("\n").split(":")[1])
    file.close()
    return (seed, start, length)

def generate_password(seed:str, start:int, length:int) -> str:
    pass

def main():
    pass

if __name__ == "__main__":
    sys.exit(main())