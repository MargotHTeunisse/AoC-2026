def read_lights_data(filename:str) -> set[tuple[int]]:
    lights = set()
    with open(filename) as file:
        for line in file:
            source, targets = line.split("-")
            lights |= {(int(source), int(t)) for t in targets.split(',')}
    return lights

def find_distances_from_light(lights_data:set[tuple[int]], source:int):
    pass       

def find_center_lights(lights_data:dict[int, tuple[int]]) -> int:
    pass