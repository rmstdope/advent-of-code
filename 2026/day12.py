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

    def get_examples(self):
        examples = []
        examples.append(Example(input_data='''Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
''', answer_a='19472200', answer_b=None))
        return examples

    # Door indices: 0=N, 1=E, 2=S, 3=W
    iN = 0
    iE = 1
    iS = 2
    iW = 3
    # (dx, dy) when moving N, E, S, W
    DIRS = [(0, -1), (1, 0), (0, 1), (-1, 0)]

    def find_door_distance(self, maze):
        # Simple BFS
        n = len(maze)
        # (N, E, S, W)
        doors = [(n // 2, 0), (n - 1, n // 2), (n // 2, n - 1), (0, n // 2)]
        matrix = []
        for _ in range(4):
            matrix.append([math.inf] * 4)
        for s, start in enumerate(doors):
            dist = {start: 0}
            queue = collections.deque([start])
            while queue:
                x, y = queue.popleft()
                for dx, dy in self.DIRS:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < n and maze[ny][nx] == '.' and (nx, ny) not in dist:
                        dist[(nx, ny)] = dist[(x, y)] + 1
                        queue.append((nx, ny))
            for e, door in enumerate(doors):
                if door in dist:
                    matrix[s][e] = dist[door]
        return matrix

    def shortest(self, template, D, starts, goals):
        # Dijkstra over nodes (x, y, door) inx a template grid
        # Multiple starts and goals to support the first level of the maze
        goals = set(goals)
        n = len(template)
        pq = [(0, s) for s in starts]
        visited = set()
        while pq:
            d, node = heapq.heappop(pq)
            if node in visited:
                continue
            visited.add(node)
            if node in goals:
                return d
            x, y, direction = node
            m = D[template[y][x]]
            # Case #1 - Move across the cell to another door
            for e in range(4):
                if m[direction][e] < math.inf:
                    heapq.heappush(pq, (d + m[direction][e], (x, y, e)))
            # Case #2 - Step through the door into the neighbouring cell
            dx, dy = self.DIRS[direction]
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n:
                heapq.heappush(pq, (d + 1, (nx, ny, (direction + 2) % 4)))
        return math.inf

    def get_center_door(self, n, direction):
        # The block's door on a side is the door of the middle cell on that side
        mid = n // 2
        match direction:
            case self.iN:
                return (mid, 0, self.iN)
            case self.iE:
                return (n - 1, mid, self.iE)
            case self.iS:
                return (mid, n - 1, self.iS)
            case self.iW:
                return (0, mid, self.iW)

    def expand(self, template, prevD):
        n = len(template)
        matrix = []
        for a in range(4):
            matrix.append([math.inf] * 4)
        # Shortest distances between center doors of the template
        for a in range(4):
            for b in range(4):
                matrix[a][b] = self.shortest(template, prevD, [self.get_center_door(n, a)], [self.get_center_door(n, b)])
        return matrix

    def solve(self, part2, input) -> str:
        templates = {}
        mazes = {}
        for roomdata in input.strip().split('\n\n\n'):
            header, template, maze = roomdata.strip().split('\n\n')
            name = header.split('"')[1]
            templates[name] = template.split('\n')
            mazes[name] = maze.split('\n')
        # In the example, only the center door of each side in a templatecan actually connect
        # to another (center) door in the adjacent template
        # Therefore, we only consider the center doors when combining templates.
        # Assume this is the case for real data
        D = {}
        for name, maze in mazes.items():
            D[name] = self.find_door_distance(maze)
        for _ in range(8):
            nextD = {}
            for name, template in templates.items():
                nextD[name] = self.expand(template, D)
            D = nextD

        top = templates['T']
        n = len(top)
        starts = []
        goals = []
        # At the first level, we need to be able to start in any of the doors on the west side
        # and reach any of the doors on the east side
        for y in range(n):
            starts.append((0, y, self.iW))
            goals.append((n - 1, y, self.iE))
        return str(self.shortest(top, D, starts, goals))

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
#solver.solve_examples_2()
#solver.solve_problem_2()
