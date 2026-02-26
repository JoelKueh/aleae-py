
import sys
from tqdm import tqdm
from aleae import *
import matplotlib.pyplot as plt

MAX_DEPTH = 1000000
TRIALS = 50

(names, lhs, rhs, rates) = rparse("p3a.r")
(init_state, conditions) = inparse("p3a.in", names)
states = []
for j in range(TRIALS):
    state = list(init_state)
    run_state = []
    n = 0
    for i in range(MAX_DEPTH):
        if not update_one(rates, lhs, rhs, state):
            break
        if state[names["y"]] == 1 and state[names["c"]] == 0 and \
            state[names["xp"]] == 0:
            if n > 1000:
                break
            n += 1
        run_state.append((state[names["z"]], state[names["y"]]))
    states.append(state[names["z"]])
plt.plot(run_state)
plt.show()
plt.hist(states, bins=np.arange(15,25)+0.5, ec="k")
plt.show()
