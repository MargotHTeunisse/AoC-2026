import sys

def read(filename) -> str:
    with open(filename) as file:
        return file.readline().strip("\n")

def travel_waypoints(program:str) -> int:
    waypoints = "roygbv"
    current_waypoint = "r"
    distance = 0
    for next_waypoint in program:
        if current_waypoint == next_waypoint:
            distance += 6
        else:
            distance += (waypoints.index(next_waypoint) - waypoints.index(current_waypoint)) % 6
        current_waypoint = next_waypoint
    return distance

def rearrange(program:str) -> str:
    waypoints = "rvbgyo"
    rearranged_program = "".join([wp*program.count(wp) for wp in waypoints])
    return rearranged_program

def main():
    program = read("day2/data/input.txt")
        
    distance = travel_waypoints(program)
    print(f"(Part 1) Travelled distance: {distance}")

    optimized_distance = travel_waypoints(rearrange(program))
    print(f"(Part 2) Optimized distance: {optimized_distance}")

if __name__ == "__main__":
    sys.exit(main())

