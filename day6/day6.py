def read_lights_data(filename:str) -> dict[int, tuple[int]]:
    lights = {}
    with open(filename) as file:
        for line in file:
            source, targets = line.split("-")
            lights[int(source)] = tuple(int(t) for t in targets.split(','))
    return lights

def find_distances_from_light(lights_data:dict[int, tuple[int]], source:int):
    pass

def find_center_lights(lights_data:dict[int, tuple[int]]) -> int:
    pass