"""Convex hull two ways, plus the polygon measurements that usually come next.

Jarvis march (gift wrapping) walks the boundary by repeatedly picking the most clockwise point from
the current one: simple to read, O(nh) for n points and h on the hull. Andrew's monotone chain sorts
once and builds the lower and upper halves: O(n log n) overall. Both return the hull counter-clockwise
with no duplicate or collinear points on the edges.
"""
from __future__ import annotations

from math import hypot


def _points(points):
    cleaned = []
    for point in points:
        if len(point) != 2:
            raise ValueError("each point must have two coordinates")
        cleaned.append((float(point[0]), float(point[1])))
    if not cleaned:
        raise ValueError("need at least one point")
    return sorted(set(cleaned))


def _cross(origin, first, second) -> float:
    return ((first[0] - origin[0]) * (second[1] - origin[1])
            - (first[1] - origin[1]) * (second[0] - origin[0]))


def _distance(first, second) -> float:
    return hypot(second[0] - first[0], second[1] - first[1])


def jarvis_march(points):
    """Gift wrapping: O(n * hull size)."""
    candidates = _points(points)
    if len(candidates) <= 2:
        return candidates
    start = candidates[0]
    hull = []
    current = start
    while True:
        hull.append(current)
        target = candidates[0] if candidates[0] != current else candidates[1]
        for point in candidates:
            if point == current:
                continue
            turn = _cross(current, target, point)
            if turn < 0 or (turn == 0 and _distance(current, point) > _distance(current, target)):
                target = point
        current = target
        if current == start:
            break
    return hull


def monotone_chain(points):
    """Sort, then build the lower and upper hulls. O(n log n)."""
    candidates = _points(points)
    if len(candidates) <= 2:
        return candidates
    lower = []
    for point in candidates:
        while len(lower) >= 2 and _cross(lower[-2], lower[-1], point) <= 0:
            lower.pop()
        lower.append(point)
    upper = []
    for point in reversed(candidates):
        while len(upper) >= 2 and _cross(upper[-2], upper[-1], point) <= 0:
            upper.pop()
        upper.append(point)
    return lower[:-1] + upper[:-1]


def polygon_area(points) -> float:
    """Shoelace area, always positive regardless of winding."""
    vertices = [(float(x), float(y)) for x, y in points]
    if len(vertices) < 3:
        return 0.0
    total = 0.0
    for index in range(len(vertices)):
        x1, y1 = vertices[index]
        x2, y2 = vertices[(index + 1) % len(vertices)]
        total += x1 * y2 - x2 * y1
    return abs(total) / 2


def _on_segment(start, end, point) -> bool:
    if abs(_cross(start, end, point)) > 1e-12:
        return False
    return (min(start[0], end[0]) - 1e-12 <= point[0] <= max(start[0], end[0]) + 1e-12
            and min(start[1], end[1]) - 1e-12 <= point[1] <= max(start[1], end[1]) + 1e-12)


def point_in_polygon(point, polygon) -> bool:
    """Ray casting; a point exactly on an edge counts as inside."""
    vertices = [(float(x), float(y)) for x, y in polygon]
    if len(vertices) < 3:
        raise ValueError("a polygon needs at least three vertices")
    x, y = float(point[0]), float(point[1])
    inside = False
    count = len(vertices)
    for index in range(count):
        first = vertices[index]
        second = vertices[(index + 1) % count]
        if _on_segment(first, second, (x, y)):
            return True
        if (first[1] > y) != (second[1] > y):
            crossing = first[0] + (y - first[1]) * (second[0] - first[0]) / (second[1] - first[1])
            if x < crossing:
                inside = not inside
    return inside
