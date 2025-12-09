import sys
import time
from itertools import pairwise
from functools import reduce
import operator
import math
from dataclasses import dataclass

filename = 'Day08/input.txt'
filename = 'Day08/test.txt'

# Part 1

@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int
    z: int

def distance(a: Coordinate, b: Coordinate):
    return math.sqrt(
        (a.x - b.x)**2 +
        (a.y - b.y)**2 +
        (a.z - b.z)**2
    )

with open(filename) as file:
    coords = []
    for line in file.read().splitlines():
        xyz = list(map(int, line.split(',')))
        coords.append(Coordinate(xyz[0], xyz[1], xyz[2]))

    distances=[]
    for (idx, c) in enumerate(coords):
        # remove all coords up to including c
        others = coords[idx + 1:]
        for o in others:
            distances.append((c, o, distance(c, o)))

    box_pairs = sorted(distances, key=lambda t: t[2])[:10]

    junctions=[{}]

    for (a, b, distance) in box_pairs:
        matches = [j for j in junctions if a in j or b in j]
        if len(matches) != 0:
            matches[0].update([a, b])
        else:
            junctions.append({a, b})


    for j in junctions:
        print(f'length: {len(j)} - {j}')
