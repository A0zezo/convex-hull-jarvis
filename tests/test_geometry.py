import random

import pytest

from hull import jarvis_march, monotone_chain, point_in_polygon, polygon_area

SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]
INTERIOR = [(0.2, 0.2), (0.5, 0.5), (0.9, 0.1)]


def test_square_hull_drops_interior_points():
    for algorithm in (jarvis_march, monotone_chain):
        hull = algorithm(SQUARE + INTERIOR)
        assert len(hull) == 4
        assert set(hull) == set(SQUARE)


def test_collinear_points_collapse_to_the_two_ends():
    line = [(0, 0), (1, 1), (2, 2), (3, 3)]
    for algorithm in (jarvis_march, monotone_chain):
        assert algorithm(line) == [(0.0, 0.0), (3.0, 3.0)]


def test_duplicates_and_single_point():
    assert monotone_chain([(1, 1), (1, 1), (1, 1)]) == [(1.0, 1.0)]
    assert jarvis_march([(2, 3)]) == [(2.0, 3.0)]
    assert jarvis_march([(0, 0), (1, 0)]) == [(0.0, 0.0), (1.0, 0.0)]


def test_both_algorithms_agree_on_random_sets():
    rng = random.Random(11)
    for _ in range(20):
        points = [(rng.uniform(-10, 10), rng.uniform(-10, 10)) for _ in range(40)]
        assert set(jarvis_march(points)) == set(monotone_chain(points))


def test_area_of_known_shapes():
    assert polygon_area(SQUARE) == pytest.approx(1.0)
    assert polygon_area(list(reversed(SQUARE))) == pytest.approx(1.0)
    assert polygon_area([(0, 0), (4, 0), (0, 3)]) == pytest.approx(6.0)
    assert polygon_area([(0, 0), (1, 1)]) == 0.0


def test_point_in_polygon():
    assert point_in_polygon((0.5, 0.5), SQUARE)
    assert point_in_polygon((0, 0), SQUARE)              # on a vertex
    assert point_in_polygon((1, 0.5), SQUARE)            # on an edge
    assert not point_in_polygon((1.5, 0.5), SQUARE)
    assert not point_in_polygon((-0.1, 0.5), SQUARE)


def test_hull_area_matches_bounding_shape():
    rng = random.Random(4)
    points = [(rng.uniform(0, 10), rng.uniform(0, 10)) for _ in range(200)]
    hull = monotone_chain(points)
    area = polygon_area(hull)
    assert 0 < area < 100
    assert all(point_in_polygon(point, hull) for point in points)


def test_validation():
    with pytest.raises(ValueError):
        monotone_chain([])
    with pytest.raises(ValueError):
        jarvis_march([(1, 2, 3)])
    with pytest.raises(ValueError):
        point_in_polygon((0, 0), [(0, 0), (1, 1)])
