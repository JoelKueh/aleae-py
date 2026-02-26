
import sys
from tqdm import tqdm
from aleae import *
import matplotlib.pyplot as plt

MAX_DEPTH = 1000000
TRIALS = 100

(names, lhs, rhs, rates) = rparse("p3b.r")
(init_state, conditions) = inparse("p3b.in", names)
states = []
for j in range(TRIALS):
    state = list(init_state)
    run_state = []
    n = 0
    for i in range(MAX_DEPTH):
        if not update_one(rates, lhs, rhs, state):
            print("hi")
            break
        if state[names["x"]] == 1 and state[names["c"]] == 0 and \
            state[names["xp"]] == 0 and state[names["i"]] == 0:
            if n > 50:
                break
            n += 1
        run_state.append((state[names["y"]], state[names["x"]]))
    states.append(state[names["y"]])
plt.plot(run_state)
plt.show()
plt.hist(states, ec="k")
plt.show()
