import argparse
from collections import Counter
from pathlib import Path

from worldforge.exporters import export_json, export_png
from worldforge.generator import generate_world


def main() -> int:
    parser = argparse.ArgumentParser(description="Gera um mapa procedural 2D e exporta PNG + JSON.")
    parser.add_argument("--width", type=int, default=128, help="largura em tiles (padrão: 128)")
    parser.add_argument("--height", type=int, default=128, help="altura em tiles (padrão: 128)")
    parser.add_argument("--seed", type=int, default=42, help="semente reproduzível")
    parser.add_argument("--out", default="output", help="pasta de saída")
    args = parser.parse_args()
    try:
        world = generate_world(args.width, args.height, args.seed)
        out = Path(args.out)
        png = export_png(world, out / "world.png")
        data = export_json(world, out / "world.json")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    counts = Counter(tile for row in world.biomes for tile in row)
    print(f"Mundo gerado: {world.width} x {world.height}, seed={world.seed}")
    print(f"Imagem: {png.resolve()}")
    print(f"Dados:  {data.resolve()}")
    print("Biomas:")
    for name, count in sorted(counts.items()):
        print(f"  {name:10} {count:6} tiles")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
