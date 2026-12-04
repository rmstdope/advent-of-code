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

def check(d):
    for length in range(1, len(d) + 1):
        pattern = {}
        matches = True
        for index, ch in enumerate(d):
            if ch == "?":
                continue

            pos = index % length
            if pos in pattern and pattern[pos] != ch:
                matches = False
                break
            pattern[pos] = ch

        if matches:
            return length
    return -10000

class Solver(BaseSolver):
    def __init__(self):
        BaseSolver.__init__(self, __file__)

    def get_examples(self):
        examples = []
        examples.append(Example(input_data='''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???''', answer_a='16', answer_b=None))
        return examples

    def solve(self, part2, input) -> str:
        data = input.splitlines()
        sum1 = 0
        for d in data:
            sum1 += check(d)
        fulld = "".join(data)
        sum2 = check(fulld)

        return str(sum1 if not part2 else sum2)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
