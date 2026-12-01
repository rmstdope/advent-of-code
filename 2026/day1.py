import numbers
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

#     def get_examples(self):
#         examples = []
#         examples.append(Example(input_data='''
#''', answer_a='', answer_b=None))
#         return examples

    def solve(self, part2, input) -> str:
        sum1 = 0
        map = {}
        for d in input.splitlines():
            x = int(d)
            if x not in map:
                map[x] = 0
            map[x] += 1
        sorted_items = sorted(map.items(), key=lambda item: item[1], reverse=True)
        sum1 = sorted_items[0][0] * sorted_items[1][0] * sorted_items[2][0]
        sorted_items = sorted(map.items(), key=lambda item: item[1], reverse=False)
        sum2 = sorted_items[0][0] * sorted_items[1][0] * sorted_items[2][0]

        return str(sum1 if not part2 else sum2)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
