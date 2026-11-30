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
        if not part2:
            input = input + input[0]
            sum1 = 0
            for i in range(len(input) - 1):
                if input[i] == input[i + 1]:
                    sum1 += int(input[i])
            return str(sum1)
        else:
            half = len(input) // 2
            sum2 = 0
            for i in range(len(input)):
                i2 = i + half
                if i2 >= len(input):
                    i2 -= len(input)
                if input[i] == input[i2]:
                    sum2 += int(input[i])
            return str(sum2)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
