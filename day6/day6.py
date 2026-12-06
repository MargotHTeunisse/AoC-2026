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

def find_center_lights(lights_data:dict[int, tuple[int]]) -> int:
    pass