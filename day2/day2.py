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

