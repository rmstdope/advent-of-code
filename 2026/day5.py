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
        examples.append(Example(
            input_data='[9] [*9] [/2] [1->9] [oct] [bksp]',
            answer_a='4268',
            answer_b='35332647',
        ))
        return examples

    def solve(self, part2, input) -> str:
        buttons = []
        index = 0
        while (start := input.find('[', index)) != -1:
            end = input.find(']', start + 1)
            if end == -1:
                break
            if end > start + 1:
                buttons.append(input[start + 1:end])
            index = end + 1

        def press(value, button):
            if button == 'oct':
                result = int(oct(value)[2:])
            elif button == 'bksp':
                result = value // 10
            elif button.startswith('*'):
                result = value * int(button[1:])
            elif button.startswith('/'):
                result = value // int(button[1:])
            elif '->' in button:
                source, destination = button.split('->')
                result = int(str(value).replace(source, destination))
            else:
                result = int(f'{value if value else ""}{button}')

            if part2 and result > 9999:
                return value
            return result

        reachable = {0}
        frontier = {0}
        presses = 0

        while frontier and (part2 or presses < 3):
            next_frontier = set()
            for value in frontier:
                for button in buttons:
                    result = press(value, button)
                    if result not in reachable:
                        next_frontier.add(result)

            reachable.update(next_frontier)
            frontier = next_frontier
            presses += 1

        return str(sum(reachable))

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
