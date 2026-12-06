import os
import numpy as np
import copy
import collections
import sympy
import heapq
import sys
import math
from functools import cache
from z3 import *
from aoctools import *
from BaseSolver import BaseSolver
from aocd.models import Example

class Solver(BaseSolver):
    def __init__(self):
        BaseSolver.__init__(self, __file__)

    def get_examples(self):
        examples = []
        examples.append(Example(
            input_data='''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3''',
            answer_a='6',
            answer_b=None,
        ))
        return examples

    def solve(self, part2, input) -> str:
        # Undirected graph
        graph = {}
        for line in input.splitlines():
            light, _, connected_lights = line.partition('-')
            light = light.strip()
            graph.setdefault(light, set())
            for connected_light in connected_lights.split(','):
                connected_light = connected_light.strip()
                if connected_light:
                    graph[light].add(connected_light)
                    graph.setdefault(connected_light, set()).add(light)

        if part2:
            anchors = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
            required = ('1', '2', '3', '2026')

            # Grid corners have two neighbors.
            corners = [light for light in graph if len(graph[light]) == 2]

            def distances_from(start):
                distances = {start: 0}
                queue = collections.deque([start])
                while queue:
                    light = queue.popleft()
                    for neighbor in graph[light]:
                        if neighbor not in distances:
                            distances[neighbor] = distances[light] + 1
                            queue.append(neighbor)
                return distances

            # Find one of the nearest corners to start with.
            to_first = distances_from(corners[0])
            adjacent_corner = min(corners[1:], key=to_first.get)
            side = to_first[adjacent_corner]
            to_second = distances_from(adjacent_corner)

            # Corners A=(0, 0), B=(side, 0)
            # A light at (x, y) is dA steps from A and dB from B, so
            # dA = x + y and dB = (side - x) + y, i.e.
            # x = (dA - dB + side) / 2; then y = dA - x.
            positions = {}
            for light in required:
                da = to_first[light]
                db = to_second[light]
                offset = da - db + side
                x = offset // 2
                positions[light] = (x, da - x)

            # Try all eight rotations and reflections of the temporary coordinates.
            for swap in (False, True):
                for x_sign, y_sign in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
                    def transform(position):
                        x, y = position
                        if swap:
                            x, y = y, x
                        return x_sign * x, y_sign * y

                    oriented = {}
                    # Transform all positions according to the current rotation/reflection
                    for light, position in positions.items():
                        oriented[light] = transform(position)
                    # Translate light 1 into place and check the other anchors.
                    origin_x, origin_y = oriented['1']
                    dx = anchors['1'][0] - origin_x
                    dy = anchors['1'][1] - origin_y
                    matches_anchors = True
                    for light in anchors:
                        if (oriented[light][0] + dx, oriented[light][1] + dy) != anchors[light]:
                            matches_anchors = False
                            break
                    if matches_anchors:
                        # Apply the same translation to light 2026.
                        x, y = oriented['2026']
                        return f'{x + dx},{y + dy}'

        # Peel off outer layers until only the center light remains.
        remaining = set(graph)
        while len(remaining) > 1:
            inner = {
                light for light in remaining
                if len(graph[light] & remaining) == 4
            }
            remaining = inner

        return next(iter(remaining))

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
