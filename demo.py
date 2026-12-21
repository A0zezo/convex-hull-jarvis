"""Compare gift wrapping with monotone chain on the same points, then use the hull."""
import random
import time

from hull import jarvis_march, monotone_chain, point_in_polygon, polygon_area

rng = random.Random(9)
points = [(rng.uniform(0, 100), rng.uniform(0, 100)) for _ in range(2000)]
interior = [(50.0, 50.0), (10.0, 90.0)]

for name, algorithm in (("jarvis march", jarvis_march), ("monotone chain", monotone_chain)):
    start = time.perf_counter()
    hull = algorithm(points)
    elapsed = (time.perf_counter() - start) * 1000
    print(f"{name:16} hull vertices {len(hull):4d}  area {polygon_area(hull):8.2f}  {elapsed:7.2f} ms")

jarvis_hull = jarvis_march(points)
chain_hull = monotone_chain(points)
print(f"same vertex set: {set(jarvis_hull) == set(chain_hull)}")

print()
print("inside tests against the hull:")
for point in [(50.0, 50.0), (0.0, 0.0), (99.0, 99.0), (-1.0, 50.0)]:
    print(f"  {point}: {point_in_polygon(point, chain_hull)}")

print()
square = [(0, 0), (1, 0), (1, 1), (0, 1)]
print(f"unit square area: {polygon_area(square)}")
print(f"point on an edge counts as inside: {point_in_polygon((0.5, 0.0), square)}")

print()
print("all points collinear:")
line = [(float(index), 2.0 * index) for index in range(10)]
print(f"  jarvis returns {jarvis_march(line)}")
