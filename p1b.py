
from aleae import *

MAX_DEPTH = 7
ITERATIONS = 100000

rates = [1, 2, 3]

lhs = [
    [2, 1, 0],
    [1, 0, 2],
    [0, 1, 1],
]

rhs = [
    [0, 0, 4],
    [0, 3, 0],
    [2, 0, 0],
]

state = [9, 8, 7]
conds = []

mean = [0, 0, 0]
for i in range(ITERATIONS):
    newstate = list(state)
    j = simulate_one(rates, lhs, rhs, newstate, MAX_DEPTH, conds)
    for i in range(len(mean)):
        mean[i] += newstate[i]
for i in range(len(mean)):
    mean[i] /= ITERATIONS
print(mean)

var = [0, 0, 0]
for i in range(ITERATIONS):
    newstate = list(state)
    j = simulate_one(rates, lhs, rhs, newstate, MAX_DEPTH, conds)
    for i in range(len(var)):
        var[i] += (newstate[i] - mean[i])**2
for i in range(len(var)):
    var[i] /= ITERATIONS
print(var)
