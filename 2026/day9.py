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
        examples.append(Example(input_data='''...#..
......
F...F.
L..7..
......
...#..''', answer_a='290521', answer_b='662985'))
        examples.append(Example(input_data='''F-7
|#|
L-J''', answer_a='50104', answer_b='50104'))
        return examples

    def solve(self, part2, input) -> str:
        grid = make_grid(input)
        h, w = len(grid), len(grid[0])
        U, D, L, R = (0, -1), (0, 1), (-1, 0), (1, 0)
        opp = {U: D, D: U, L: R, R: L}
        conns = {'|': {U, D}, '-': {L, R}, 'F': {D, R},
                 '7': {D, L}, 'L': {U, R}, 'J': {U, L}}
        cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

        cand = {}
        for y in range(h):
            for x in range(w):
                c = grid[y][x]
                if c == '.':
                    cand[(x, y)] = set(conns)
                elif c != '#':
                    cand[(x, y)] = {c}

        def agrees(cand, x, y, d, connects):
            # Agrees in direction d?
            if (x, y) not in cand:
                return not connects
            for s in cand[(x, y)]:
                if (d in conns[s]) == connects:
                    return True
            return False

        def follow(cand, origin):
            # Check if a loop is found by walking from origin
            shape = next(iter(cand[origin]))
            dir = next(iter(conns[shape]))
            cur = (origin[0] + dir[0], origin[1] + dir[1])
            prev = origin
            steps = 0
            while cur in cand and len(cand[cur]) == 1 and cur != origin:
                shape = next(iter(cand[cur]))
                for d in conns[shape]:
                    n = (cur[0] + d[0], cur[1] + d[1])
                    if n != prev:
                        nxt = n
                prev, cur = cur, nxt
                steps += 1
            return cur, steps

        def reduce(cand, newly):
            updated = True
            while updated:
                updated = False

                # Prune all candidates that do not agree with neighbours
                for (x, y) in cand:
                    if grid[y][x] != '.':
                        continue
                    keep = set()
                    for s in cand[(x, y)]:
                        possible = True
                        for d in (U, D, L, R):
                            connects = d in conns[s]
                            if not agrees(cand, x + d[0], y + d[1], opp[d], connects):
                                possible = False
                                break
                        if possible:
                            keep.add(s)
                    if not keep:
                        return False
                    if keep != cand[(x, y)]:
                        cand[(x, y)] = keep
                        updated = True
                        if len(keep) == 1:
                            newly.append((x, y))

                if part2:
                    # Branch pruning if a newly settled tile closed a small loop
                    for start in newly:
                        end, steps = follow(cand, start)
                        if end == start and steps + 1 != len(cand):
                            return False

            return True

        def search(cand, newly):
            if not reduce(cand, newly):
                return None
            # Pick tile with the fewest options
            best = None
            for cell, shapes in cand.items():
                if len(shapes) > 1:
                    if best is None or len(shapes) < len(cand[best]):
                        best = cell
            if best is None:
                # We have a winner!
                return cand
            for s in cand[best]:
                attempt = copy.deepcopy(cand)
                attempt[best] = {s}
                result = search(attempt, [best])
                if result is not None:
                    return result
            return None

        if part2:
            sys.setrecursionlimit(100000)
            solution = search(cand, [])
            if solution is None:
                return 'no solution'
        else:
            reduce(cand, [])
            solution = cand

        total = 0
        for (x, y), shapes in solution.items():
            if len(shapes) == 1:
                for shape in shapes:
                    total += cost[shape] * (1 + y + 1000 * x)
        print(total)
        return str(total)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
