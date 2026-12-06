from worldforge.generator import generate_world


def test_seed_is_reproducible():
    a = generate_world(24, 20, 123)
    b = generate_world(24, 20, 123)
    assert a.biomes == b.biomes
    assert a.elevation == b.elevation


def test_dimensions_and_known_biomes():
    world = generate_world(20, 16, 4)
    assert len(world.biomes) == 16
    assert all(len(row) == 20 for row in world.biomes)
    assert set(tile for row in world.biomes for tile in row) <= {
        "ocean",
        "beach",
        "plains",
        "forest",
        "mountain",
        "snow",
    }
