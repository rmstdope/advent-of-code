import os
import numpy as np
import copy
import collections
import networkx as nx
import sympy
import heapq
import sys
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
        examples.append(Example(input_data='''Seed: abcde
Password start: 60
Password length: 8''', answer_a='dceacbed', answer_b='edebcaac'))
        return examples

    def solve(self, part2, input) -> str:
        data = input.splitlines()
        sum1 = 0
        seed = data[0][6:]
        start = int(data[1][16:])
        length = int(data[2][17:])
        if part2:
            start += 100000000000000

        def find_step(offset):
            step = 1
            added = 1
            while added <= offset:
                step += 1
                added += step
            return step

        password = ''
        # Step n have added n(n + 1) / 2 characters in total
        for i in range(length):
            index = start + i - 1
            # Reverse step the index to find its source in the original seed
            while index >= len(seed):
                d = index - len(seed)
                step = find_step(d)
                # The string length just before that step starts
                previous_length = len(seed) + (step - 1) * step // 2
                offset = index - previous_length
                source_start = step - 1
                source_end = source_start + step - 1
                # Count backwards from source end
                index = source_end - offset
            password += seed[index]
        return password


solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
