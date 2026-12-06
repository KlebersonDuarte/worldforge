"""Ruído de valor 2D: uma grade aleatória interpolada suavemente."""

import random


def _smooth(t: float) -> float:
    # Smoothstep evita mudanças abruptas nas bordas das células do ruído.
    return t * t * (3 - 2 * t)


def value_noise(width: int, height: int, seed: int, scale: int = 12) -> list[list[float]]:
    if width < 1 or height < 1 or scale < 1:
        raise ValueError("Largura, altura e escala devem ser positivas.")
    rng = random.Random(seed)
    grid_w = max(2, width // scale + 2)
    grid_h = max(2, height // scale + 2)
    lattice = [[rng.random() for _ in range(grid_w)] for _ in range(grid_h)]
    field = []
    for y in range(height):
        row = []
        gy = y / scale
        y0 = int(gy)
        fy = _smooth(gy - y0)
        for x in range(width):
            gx = x / scale
            x0 = int(gx)
            fx = _smooth(gx - x0)
            a = lattice[y0][x0]
            b = lattice[y0][x0 + 1]
            c = lattice[y0 + 1][x0]
            d = lattice[y0 + 1][x0 + 1]
            top = a + (b - a) * fx
            bottom = c + (d - c) * fx
            row.append(top + (bottom - top) * fy)
        field.append(row)
    return field
