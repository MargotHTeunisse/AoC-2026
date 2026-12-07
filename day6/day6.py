import sys
import numpy as np
from matplotlib import pyplot as plt

Coordinate = tuple[int, int]

def read_lights_data(filename:str) -> dict[int, tuple[int]]:
    lights = {}
    with open(filename) as file:
        for line in file:
            source, targets = line.split("-")
            lights[int(source)] = tuple(int(t) for t in targets.split(','))
    return lights

def convert_to_edges(lights_data:dict[int, tuple[int]]) -> set[tuple[int]]:
    return {(source, target) for source in lights_data for target in lights_data[source]}

def find_distances_from_light(lights_data:dict[int, tuple[int]], source:int):
    distances = {}
    queue = {source,}
    edges = convert_to_edges(lights_data)
    
    current_distance = 0
    while any(queue):
        new_queue = set()
        for light in queue:
            distances[light] = current_distance
            new_queue |= {edge[1] for edge in edges if edge[0] == light and edge[1] not in distances}
            new_queue |= {edge[0] for edge in edges if edge[1] == light and edge[0] not in distances}
        current_distance += 1
        queue = new_queue
    return distances

def find_corners(lights_data:dict[int, tuple[int]]):
    num_edges = {light:len(lights_data[light]) for light in lights_data}
    edges = convert_to_edges(lights_data)
    for (source, target) in edges:
        if target in lights_data:
            if (target, source) in lights_data[target]:
                continue
        if target not in num_edges:
            num_edges[target] = 0
        num_edges[target] += 1
    return {light for light in num_edges if num_edges[light] == 2}

def find_center_light(lights_data:dict[int, tuple[int]]) -> int:
    distances_from_corners = [find_distances_from_light(lights_data, corner)
                              for corner in find_corners(lights_data)]
    for light in distances_from_corners[0]:
        if distances_from_corners[0][light] != distances_from_corners[1][light]:
            continue
        if distances_from_corners[0][light] != distances_from_corners[2][light]:
            continue
        if distances_from_corners[0][light] != distances_from_corners[3][light]:
            continue
        return light

    raise Exception("No center light could be found.")

def draw_radius_around_center(center:Coordinate, radius:int) -> set[Coordinate]:
    coordinates = {(center[0]+x, center[1]+radius-x) for x in range(radius+1)}
    coordinates |= {(center[0]+x, center[1]-radius+x) for x in range(radius+1)}
    coordinates |= {(center[0]+x, center[1]-radius-x) for x in range(-radius, 0)}
    coordinates |= {(center[0]+x, center[1]+radius+x) for x in range(-radius, 0)}
    return coordinates

def trilaterate(lights_data:dict[int, tuple[int]], target:int, 
                coord1:Coordinate,
                coord2:Coordinate,
                coord3:Coordinate,
                visualize=False):
    distances_from_target = find_distances_from_light(lights_data, target)

    # Find intersection between the three 'circles'; this should be a point.
    first_radius = draw_radius_around_center(coord1, distances_from_target[1])
    second_radius = draw_radius_around_center(coord2, distances_from_target[2])
    third_radius = draw_radius_around_center(coord3, distances_from_target[3])

    if visualize:
        plt.scatter(*np.array([coord1]+list(first_radius)).transpose())
        plt.scatter(*np.array([coord2]+list(second_radius)).transpose())
        plt.scatter(*np.array([coord3]+list(third_radius)).transpose())
        plt.title("Trilateration (Day 6, part 2)")
        plt.show()

    possible_coordinates = (first_radius & second_radius) & third_radius

    if len(possible_coordinates) > 1:
        raise Exception("Could not narrow down position to a single coordinate.")

    return possible_coordinates.pop()

def main():
    lights_data = read_lights_data("day6/data/input.txt")

    print(f"(Part 1) The center light is {find_center_light(lights_data)}.")

    print(f"(Part 2) The coordinate of light 2026 is {trilaterate(lights_data, 2026, 
                                (47, 30), (29, 59), (56, 35), visualize=True)}.")

if __name__ == "__main__":
    sys.exit(main())
        
    