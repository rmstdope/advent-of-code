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
import z3
from aoctools import *
from BaseSolver import BaseSolver
from aocd.models import Example

class Solver(BaseSolver):
    def __init__(self):
        BaseSolver.__init__(self, __file__)

    def get_examples(self):
        examples = []
        examples.append(Example(
            input_data='''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
X is at 42,24''',
            answer_a='10185,13797',
            answer_b='42,24',
        ))
        return examples

    def solve(self, part2, input) -> str:
        target = 'X' if part2 else 'SHOVEL'
        x_solver = z3.Solver()
        y_solver = z3.Solver()
        locations = {}

        def location(name):
            if name not in locations:
                locations[name] = z3.Real(name)
            return locations[name]

        for line in input.splitlines():
            name, instruction = line.split(' is ')
            var = location(name)

            if instruction.startswith('at '):
                absolute_x, absolute_y = map(int, instruction[3:].split(','))
                x_solver.add(var == absolute_x)
                y_solver.add(var == absolute_y)
            elif instruction.startswith('between '):
                first, second = instruction[8:].split(' and ')
                first = location(first)
                second = location(second)
                x_solver.add(2 * var == first + second)
                y_solver.add(2 * var == first + second)
            else:
                offset, reference = instruction.split(' from ')
                dx, dy = map(int, offset.split(','))
                reference = location(reference)
                x_solver.add(var == reference + dx)
                y_solver.add(var == reference + dy)

        x_solver.check()
        y_solver.check()

        var = location(target)
        x = x_solver.model().eval(var)
        y = y_solver.model().eval(var)
        return f'{x.numerator_as_long()},{y.numerator_as_long()}'

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
