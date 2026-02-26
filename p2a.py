
import sys
from tqdm import tqdm
from aleae import *

MAX_DEPTH = 10000000000
NUM_ITERS = 1000

moi = int(sys.argv[1])

(names, lhs, rhs, rates) = rparse("lambda.r")
(state, conditions) = inparse("lambda.in", names)
state[names["MOI"]] = moi
res = simulate(rates, lhs, rhs, state, NUM_ITERS, MAX_DEPTH, conditions)

