import os
import numpy as np
import copy
import collections
import networkx as nx
import sympy
import heapq
import sys
import math
import itertools
from functools import cache
from z3 import *
from aoctools import *
from BaseSolver import BaseSolver
from aocd.models import Example

class Solver(BaseSolver):
    def __init__(self):
        BaseSolver.__init__(self, __file__)
        self.directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    def get_examples(self):
        examples = []
        examples.append(Example(input_data='''###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################''', answer_a='48384', answer_b='11424'))
        return examples

    def get_robots_and_shelters(self, grid):
        robots, shelters = [], []
        for y, row in enumerate(grid):
            for x, ch in enumerate(row):
                if ch == '@':
                    robots.append((y, x))
                elif ch == 'S':
                    shelters.append((y, x))
        return robots, shelters

    # For each robot, BFS to each shelter
    def shelter_distances(self, grid):
        robots, shelters = self.get_robots_and_shelters(grid)

        shelter_index = {}
        for i, pos in enumerate(shelters):
            shelter_index[pos] = i
        dist = []
        for start in robots:
            row_dist = [math.inf] * len(shelters)
            seen = {start}
            queue = collections.deque([(start, 0)])
            while queue:
                (y, x), d = queue.popleft()
                if (y, x) in shelter_index:
                    row_dist[shelter_index[(y, x)]] = d
                for dy, dx in self.directions:
                    ny, nx = y + dy, x + dx
                    if (0 <= ny < len(grid) and 0 <= nx < len(grid[ny])
                            and grid[ny][nx] != '#' and (ny, nx) not in seen):
                        seen.add((ny, nx))
                        queue.append(((ny, nx), d + 1))
            dist.append(row_dist)
        return dist

    # BFS from all shelters simultaneously
    def distance_to_nearest_shelter(self, grid):
        dist = {}
        queue = collections.deque()
        _, shelters = self.get_robots_and_shelters(grid)
        for y, x in shelters:
            dist[(y, x)] = 0
            queue.append((y, x))

        while queue:
            y, x = queue.popleft()
            for dy, dx in self.directions:
                ny, nx = y + dy, x + dx
                if grid[ny][nx] != '#' and (ny, nx) not in dist:
                    dist[(ny, nx)] = dist[(y, x)] + 1
                    queue.append((ny, nx))
        return dist

    # Use A*, Dijkstra is too slow
    def broadcast_moves(self, grid):
        robots, _ = self.get_robots_and_shelters(grid)
        dist = self.distance_to_nearest_shelter(grid)

        start = tuple(robots)

        def heuristics(robots):
            return max(dist[pos] for pos in robots)

        best = {start: 0}
        queue = [(heuristics(start), 0, start)]
        while queue:
            _, moves, robots = heapq.heappop(queue)
            if all(dist[pos] == 0 for pos in robots):
                return moves

            for dy, dx in self.directions:
                new_robots = []
                for y, x in robots:
                    if grid[y + dy][x + dx] == '#':
                        new_robots.append((y, x))
                    else:
                        new_robots.append((y + dy, x + dx))
                new_robots = tuple(new_robots)

                if moves + 1 < best.get(new_robots, math.inf):
                    best[new_robots] = moves + 1
                    heapq.heappush(queue, (moves + 1 + heuristics(new_robots), moves + 1, new_robots))
        return None

    def solve(self, part2, input) -> str:
        input = input.split('\n\n')
        sum1 = 1
        for inp in input:
            grid = make_grid(inp)
            dist = self.shelter_distances(grid)
            
            best = 0
            if not part2:
                for robot_dists in dist:
                    best += min(robot_dists)
            else:
                best = self.broadcast_moves(grid)
            sum1 *= best

        return str(sum1)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
