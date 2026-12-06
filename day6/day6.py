def read_lights_data(filename:str) -> set[tuple[int]]:
    lights = set()
    with open(filename) as file:
        for line in file:
            source, targets = line.split("-")
            lights |= {(int(source), int(t)) for t in targets.split(',')}
    return lights

def find_distances_from_light(lights_data:set[tuple[int]], source:int):
    distances = {}
    queue = {source,}
    current_distance = 0
    while any(queue):
        new_queue = set()
        for light in queue:
            distances[light] = current_distance
            new_queue |= {edge[1] for edge in lights_data if edge[0] == light and edge[1] not in distances}
            new_queue |= {edge[0] for edge in lights_data if edge[1] == light and edge[0] not in distances}
        current_distance += 1
        queue = new_queue
    return distances

def find_center_lights(lights_data:dict[int, tuple[int]]) -> int:
    pass