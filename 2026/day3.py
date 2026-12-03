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
from aoctools import make_grid
from BaseSolver import BaseSolver
from aocd.models import Example

class Solver(BaseSolver):
    def __init__(self):
        BaseSolver.__init__(self, __file__)

    def get_examples(self):
        examples = []
        examples.append(Example(input_data='''#####
#####
#####
#####
#####''', answer_a='30', answer_b=None))
        return examples

    def is_tree(self, grid, x, y, x2, y2):
        dx = x2 - x
        dy = y2 - y
        nx = x - dy
        ny = y + dx
        nx2 = x2 - dy
        ny2 = y2 + dx
        if nx < 0 or nx2 >= len(grid[0]):
            return False
        if ny < 0 or ny2 >= len(grid):
            return False

        if grid[y][x] == '#' and grid[y2][x2] == '#' and grid[ny][nx] == '#' and grid[ny2][nx2] == '#':
            return True
        return False
    
    def solve(self, part2, input) -> str:
        grid = make_grid(input)
        sum1 = 0
        for y in range(len(grid)):
            for x in range(len(grid[0]) - 1):
                for x2 in range(x + 1, len(grid[0])):
                    if self.is_tree(grid, x, y, x2, y):
                        sum1 +=1
        sum2 = 0
        for y in range(len(grid)):
            for x in range(len(grid[0]) - 1):
                for x2 in range(x + 1, len(grid[0])):
                    dx = x2 - x
                    for y2 in range(y, len(grid)):
                        yx = y2 - y
                        if self.is_tree(grid, x, y, x2, y2):
                            sum2 += 1
        return str(sum1 if not part2 else sum2)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
