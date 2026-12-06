from dataclasses import dataclass

from worldforge.noise import value_noise

BIOME_COLORS = {
    "ocean": (38, 91, 150),
    "beach": (221, 205, 142),
    "plains": (127, 180, 91),
    "forest": (47, 117, 65),
    "mountain": (123, 119, 112),
    "snow": (232, 238, 240),
}


@dataclass
class WorldMap:
    width: int
    height: int
    seed: int
    elevation: list[list[float]]
    moisture: list[list[float]]
    biomes: list[list[str]]


def generate_world(width: int = 128, height: int = 128, seed: int = 42) -> WorldMap:
    if width < 8 or height < 8:
        raise ValueError("Use no mínimo 8 x 8 células para produzir um mapa útil.")
    elevation = value_noise(width, height, seed, scale=max(4, min(width, height) // 8))
    moisture = value_noise(width, height, seed + 10_007, scale=max(3, min(width, height) // 6))
    biomes = []
    for y in range(height):
        row = []
        for x in range(width):
            h, wet = elevation[y][x], moisture[y][x]
            if h < 0.30:
                biome = "ocean"
            elif h < 0.36:
                biome = "beach"
            elif h > 0.79:
                biome = "snow"
            elif h > 0.68:
                biome = "mountain"
            elif wet > 0.56:
                biome = "forest"
            else:
                biome = "plains"
            row.append(biome)
        biomes.append(row)
    return WorldMap(width, height, seed, elevation, moisture, biomes)
