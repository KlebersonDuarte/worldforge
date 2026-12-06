import json
from pathlib import Path

from PIL import Image

from worldforge.generator import BIOME_COLORS, WorldMap


def export_png(world: WorldMap, path: str | Path, scale: int = 4) -> Path:
    path = Path(path)
    image = Image.new("RGB", (world.width, world.height))
    pixels = image.load()
    for y, row in enumerate(world.biomes):
        for x, biome in enumerate(row):
            pixels[x, y] = BIOME_COLORS[biome]
    if scale > 1:
        image = image.resize((world.width * scale, world.height * scale), Image.Resampling.NEAREST)
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)
    return path


def export_json(world: WorldMap, path: str | Path) -> Path:
    path = Path(path)
    payload = {
        "format": "worldforge-map-v1",
        "seed": world.seed,
        "width": world.width,
        "height": world.height,
        "legend": BIOME_COLORS,
        "biomes": world.biomes,
        "elevation": world.elevation,
        "moisture": world.moisture,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path
