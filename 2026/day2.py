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
        examples.append(Example(input_data='''vvvvvv''', answer_a='35', answer_b=None))
        return examples

    def solve(self, part2, input) -> str:
        data = input.splitlines()
        sum1 = 0
        order = 'roygbv'
        current = 0
        if part2:
            newdata = '';
            for _ in range(data[0].count('r')):
                newdata += 'r'
            for _ in range(data[0].count('v')):
                newdata += 'v'
            for _ in range(data[0].count('b')):
                newdata += 'b'
            for _ in range(data[0].count('g')):
                newdata += 'g'
            for _ in range(data[0].count('y')):
                newdata += 'y'
            for _ in range(data[0].count('o')):
                newdata += 'o'
            data[0] = newdata
        for d in data[0]:
            n = order.index(d)
            newcurrent = n
            if n <= current:
                n += 6
            sum1 += n - current
            current = newcurrent
        return str(sum1)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
