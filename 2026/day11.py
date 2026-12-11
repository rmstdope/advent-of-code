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
        examples.append(Example(input_data='''acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359''', answer_a='3545', answer_b='40'))
        return examples

    def part2(self, lines):

        def intersect(a, b):
            out = []
            for alo, ahi in a:
                for blo, bhi in b:
                    lo, hi = max(alo, blo), min(ahi, bhi)
                    if lo <= hi:
                        out.append((lo, hi))
            return out

        def merge(ranges):
            out = []
            for lo, hi in sorted(ranges):
                if out and lo <= out[-1][1] + 1:
                    out[-1] = (out[-1][0], hi)
                else:
                    out.append((lo, hi))
            return out

        allowed = [(2026, 2026)]
        for line in reversed(lines):
            w = line.split()
            if w[2] == 'acc':
                # acc = acc + X  ->  before = after - X
                shift = int(w[4])
                before = []
                for after_lo, after_hi in allowed:
                    before.append((after_lo - shift, after_hi - shift))
            else:
                # acc = X - acc  ->  before = X - after
                x = int(w[2])
                before = []
                for lo, hi in allowed:
                    before.append((x - hi, x - lo))

            if len(w) > 5:
                INF = 10**30
                if w[7] == '<':
                    run_cond = [(-INF, int(w[8]) - 1)]
                    skip_cond = [(int(w[8]), INF)]
                else:
                    run_cond = [(int(w[8]) + 1, INF)]
                    skip_cond = [(-INF, int(w[8]))]
                ran = intersect(before, run_cond)
                skipped = intersect(allowed, skip_cond)
                allowed = merge(ran + skipped)
            else:
                allowed = merge(before)

        sum2 = 0
        for lo, hi in allowed:
            sum2 += hi - lo + 1
        return sum2

    def solve(self, part2, input) -> str:
        data = input.splitlines()
        if part2:
            return str(self.part2(data))
        sum1 = 0
        acc = 2026
        for d in data:
            w = d.split(' ')
            if len(w) > 5:
                if w[7] == '>':
                    if acc <= int(w[8]):
                        continue
                else:
                    if acc >= int(w[8]):
                        continue
            if w[2] == 'acc':
                acc += int(w[4])
            else:
                acc = int(w[2]) - acc
        return str(acc)

solver = Solver()

solver.solve_examples_1()
solver.solve_problem_1()
solver.solve_examples_2()
solver.solve_problem_2()
