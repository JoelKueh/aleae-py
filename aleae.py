
# CRN is stored in the form of a matrx.
# Positibe entries are products, negative entries are reactants.
# State (particle counts) are stored in a vector.
# Adding the row for a reaction to the state vector is equivalent to
# firing the reaction.

from enum import Enum
import numpy as np
import random
import math


# Enum that holds the different comparison operators.
class Comp(Enum):
    LT = -2
    LE = -1
    EQ = 0
    GE = 1
    GT = 2


# Class that represents a simulation stopping condition.
class Cond:
    def __init__(self, reactant, comp, value):
        self.reactant = reactant
        self.comp = comp
        self.value = value

    def eval(self, state):
        if (self.comp == Comp.LT):
            return state[self.reactant] < self.value
        elif (self.comp == Comp.LE):
            return state[self.reactant] <= self.value
        elif (self.comp == Comp.EQ):
            return state[self.reactant] == self.value
        elif (self.comp == Comp.GE):
            return state[self.reactant] >= self.value
        else:
            return state[self.reactant] > self.value


# Given Nx1 rate vector, NxM CRN matrix, Nx1 state vector,
# returns Nx1 vector of firing probabilities.
def crn_probs(rates, lhs, state):
    propensities = []
    for i in range(len(lhs)):
        reactants = lhs[i]
        propensity = rates[i]
        for i in range(len(reactants)):
            reactant = reactants[i]
            quantity = state[i]
            if quantity < reactant:
                propensity = 0
            if reactant > 0:
                propensity *= math.comb(quantity, reactant)
        propensities.append(propensity)
    total = sum(propensities)
    if total == 0:
        return None
    probabilities = [p / total for p in propensities]
    return probabilities


# Runs one update iteration in a CRN simulation.
def update_one(rates, lhs, rhs, state):
    probs = crn_probs(rates, lhs, state)
    if probs == None:
        return False
    for i in range(1, len(probs)):
        probs[i] = probs[i-1] + probs[i]
    r = random.random()
    for i in range(len(probs)):
        if r < probs[i]:
            for j in range(len(state)):
                state[j] -= lhs[i][j]
                state[j] += rhs[i][j]
            return True
    return True


# Runs one simulation iteration until a condition in 'conds' is achieved or
# 'max_depth' is reached. Returns the index of the achieved condition or -1.
def simulate_one(rates, lhs, rhs, state, max_depth, conds):
    for i in range(max_depth):
        if not update_one(rates, lhs, rhs, state):
            return -1
        for j in range(len(conds)):
            if (conds[j].eval(state)):
                return j
    return -1


# Given NxM lhs and rhs matrix and Nx1 state vector, performs a CRN simulation
# for 'iter' iterations to max_depth or until a condition in conds is met.
def simulate(rates, lhs, rhs, state, iter, max_depth, conds):
    score = [0] * len(conds)
    for i in range(iter):
        newstate = list(state)
        j = simulate_one(rates, lhs, rhs, newstate, max_depth, conds)
        if (j >= 0):
            score[j] += 1
    return score
        

# Produces (names, lhs, rhs, rates) given a .r file.
def rparse(rfname):
    # Arrays to populate
    lhs = []
    rhs = []
    rates = []

    # Parser variables
    name_num = 0
    names = {}
    quantity = 1
    reactant = None

    # Populate dictionaries in lhs, rhs, and rates
    f = open(rfname)
    for line in f.readlines():
        lhs.append({})
        rhs.append({})
        current = lhs
        for item in line.split(' '):
            if current is rates:
                rates.append(float(item))
                continue
            
            if item.isdigit():
                quantity = int(item)
            elif item == ":":
                if reactant != None:
                    current[-1][reactant] = quantity
                quantity = 1
                reactant = None
                if current is lhs:
                    current = rhs
                else:
                    current = rates
            else:
                if reactant != None:
                    current[-1][reactant] = quantity
                if item not in names:
                    names[item] = name_num
                    name_num += 1
                reactant = names[item]
                quantity = 1

    # Convert dictionaries in lhs and rhs to flat lists.
    for i in range(len(lhs)):
        lhs_dict = lhs[i]
        rhs_dict = rhs[i]
        lhs[i] = [0] * len(names)
        rhs[i] = [0] * len(names)
        for item in lhs_dict:
            lhs[i][item] = lhs_dict[item]
        for item in rhs_dict:
            rhs[i][item] = rhs_dict[item]
            
    return (names, lhs, rhs, rates)


def inparse(infname, names):
    # Populate dictionaries in lhs, rhs, and rates
    f = open(infname)
    state = [0] * len(names)
    conditions = []
    for line in f.readlines():
        spl = line.split(' ')
        name = spl[0]
        quantity = spl[1]
        comp = spl[2]

        state[names[name]] = int(quantity)
        if comp == "GT":
            conditions.append(Cond(names[name], Comp.GT, int(spl[3])))
        elif comp == "GE":
            conditions.append(Cond(names[name], Comp.GE, int(spl[3])))
        elif comp == "EQ":
            conditions.append(Cond(names[name], Comp.EQ, int(spl[3])))
        elif comp == "LE":
            conditions.append(Cond(names[name], Comp.LE, int(spl[3])))
        elif comp == "LT":
            conditions.append(Cond(names[name], Comp.LT, int(spl[3])))

    return (state, conditions)
