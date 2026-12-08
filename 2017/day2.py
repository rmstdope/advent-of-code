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
        data = input.splitlines()
        sum1 = 0
        for d in data:
            numbers = [int(x) for x in d.split()]
            sum1 += max(numbers) - min(numbers)
        data = input.splitlines()
        sum2 = 0
        for d in data:
            numbers = [int(x) for x in d.split()]
            for i in range(len(numbers) - 1):
                x = numbers[i]
                for j in range(i + 1, len(numbers)):
                    y = numbers[j]
                    if x % y == 0:
                        sum2 += x // y
                        break
                    if y % x == 0:
                        sum2 += y // x
                        break
        return str(sum2 if part2 else sum1)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
