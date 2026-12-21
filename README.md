# convex-hull-jarvis

Convex hull two ways: Jarvis march (gift wrapping) and Andrew's monotone chain, with the polygon measurements that usually follow: area by the shoelace formula and point-in-polygon by ray casting. Both hulls come back counter-clockwise with no collinear points on the edges.

## Layout

```
hull/geometry.py     jarvis_march, monotone_chain, polygon_area, point_in_polygon
tests/test_geometry.py 8 tests
demo.py                the run below
```

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest -q
```

## Real output

`python demo.py`:

```
jarvis march     hull vertices   20  area  9908.25     6.81 ms
monotone chain   hull vertices   20  area  9908.25     2.02 ms
same vertex set: True

inside tests against the hull:
  (50.0, 50.0): True
  (0.0, 0.0): False
  (99.0, 99.0): False
  (-1.0, 50.0): False

unit square area: 1.0
point on an edge counts as inside: True

all points collinear:
  jarvis returns [(0.0, 0.0), (9.0, 18.0)]
```

`python -m pytest -q`:

```
........                                                                 [100%]
8 passed in 0.01s
```

## What the numbers say

- On 2000 random points the hull has 20 vertices and an area of 9908.25 inside a 100x100 box. Both algorithms return the same vertex set.
- Time: jarvis march 6.81 ms, monotone chain 2.02 ms. The gap is the expected O(nh) against O(n log n), and it widens as the hull grows.
- Point-in-polygon agrees with the eye: the centre is inside, a corner of the bounding box is outside, and a point exactly on an edge counts as inside.
- Ten collinear points collapse to the two endpoints, in both algorithms.

## Limits

- Float arithmetic with no exact geometric predicates. Points that are collinear to within rounding can land on either side, which changes the hull on degenerate input.
- Jarvis march is O(n * h). On a hull where most points are on the boundary it degenerates to O(n^2).
- Point-in-polygon assumes a simple polygon; self-intersecting input gives meaningless answers.
- Duplicates are removed through a set, so identical points collapse and output order is deterministic but not insertion order.
- Two dimensions only.
