
from aleae import *
import matplotlib.pyplot as plt

MAX_DEPTH = 100_000
ITERATIONS = 100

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

state = [110, 26, 55]

conds = [
    Cond(0, Comp.GE, 150),
    Cond(1, Comp.LT, 10),
    Cond(2, Comp.GT, 100)
]

# Compute the score
print(simulate(rates, lhs, rhs, state, ITERATIONS, MAX_DEPTH, conds))

# Run one more example iteration to generate a figure.
states = []
cont = True
for i in range(MAX_DEPTH):
    if not update_one(rates, lhs, rhs, state):
        break
    states.append((state[0], state[1], state[2]))
    for j in range(len(conds)):
        if (conds[j].eval(state)):
            cont = False
    if not cont:
        break
plt.plot(range(len(states)), states)
plt.show()
