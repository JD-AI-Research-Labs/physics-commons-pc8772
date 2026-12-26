# SPDX-License-Identifier: Apache-2.0
"""Finite deterministic checks for the path replacements, not a CLT simulation."""
from heapq import heappop, heappush
from itertools import product
from random import Random


def distances(edges, start):
    dist = {start: 0}
    queue = [(0, start)]
    while queue:
        t, u = heappop(queue)
        if t != dist[u]:
            continue
        x, y = u
        for v in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
            key = tuple(sorted((u, v)))
            if key not in edges:
                continue
            cost = t + edges[key]
            if cost < dist.get(v, float("inf")):
                dist[v] = cost
                heappush(queue, (cost, v))
    return dist


def subbox(edges, a, b):
    # Remove vertical edges at both endpoints.
    return {(u, v): c for (u, v), c in edges.items()
            if a <= u[0] and v[0] <= b and
            not (u[0] == v[0] and u[0] in (a, b))}


def transfers(edges, a, b, h):
    box = subbox(edges, a, b)
    rows = range(-h, h+1)
    times = []
    for y in rows:
        d = distances(box, (a, y))
        times.extend(d[b, z] for z in rows)
    return min(times), max(times)


def passage(edges, n):
    return distances(edges, (0, 0))[n, 0]


def check():
    rng = Random(8772)
    trials = repairs = hits = 0
    for h, length, case in product(range(1, 4), (2, 3, 5), range(30)):
        n = length * 4
        weights = (0, 1, 12) if case % 2 else (1, 3, 4, 10)
        edges = {}
        for x, y in product(range(-2, n+3), range(-h, h+1)):
            if x < n+2:
                edges[(x, y), (x+1, y)] = rng.choice(weights)
            if y < h:
                edges[(x, y), (x, y+1)] = rng.choice(weights)
        old = passage(edges, n)
        x0 = transfers(edges, 0, n, h)[0]
        if old < passage(subbox(edges, 0, n), n):
            hits += 1
        slab = [transfers(edges, a, a+length, h)
                for a in range(0, n, length)]
        assert sum(x for x, _ in slab) <= x0 <= old
        assert old - x0 <= sum(u-x for x, u in (slab[0], slab[-1]))
        repairs += 1
        for i, (x, u) in enumerate(slab):
            a, b = i * length, (i+1) * length
            for include_ends in (False, True):
                changed = edges.copy()
                for e in edges:
                    l, r = e[0][0], e[1][0]
                    if (a <= l <= r <= b and
                            (include_ends or l != r or l not in (a, b))):
                        changed[e] = rng.choice(weights)
                x1, u1 = transfers(changed, a, b, h)
                new = passage(changed, n)
                fresh = transfers(changed, 0, n, h)[0]
                assert x1-u <= new-old <= u1-x
                assert x1-u <= fresh-x0 <= u1-x
                trials += 1
    print("Endpoint repairs:", repairs)
    print("Strict gains with exterior or end-column edges:", hits)
    print("Resamplings checked for both observables:", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
