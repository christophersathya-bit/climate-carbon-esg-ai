"""Lecture 5: How Machines Learn. Split 100 days, then compare a line with a model that only remembers."""
import numpy as np

# 100 invented days of one office building
rng = np.random.default_rng(4)
temp = rng.uniform(18, 34, 100)                              # feature: temperature in °C
power = np.round(100 + 5 * temp + rng.normal(0, 12, 100))    # target: power use in kWh

# The days are already in random order. For your own data, mix them first:
days = np.random.default_rng(1).permutation(100)
print("Shared days in the example split:", len(set(days[:80]) & set(days[80:])))

train, test = slice(0, 80), slice(80, 100)

# Model A: a straight line
slope, start = np.polyfit(temp[train], power[train], 1)
line = lambda t: slope * t + start

# Model B: a list. It returns the answer of the most similar training day
memory = lambda t: np.array([power[train][np.argmin(abs(temp[train] - x))] for x in t])

for name, model in (("A: a line", line), ("B: a list", memory)):
    e_train = np.mean(abs(model(temp[train]) - power[train]))
    e_test = np.mean(abs(model(temp[test]) - power[test]))
    print(f"{name}   average error: training days {e_train:.0f} kWh, test days {e_test:.0f} kWh")
