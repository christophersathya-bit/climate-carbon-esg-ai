"""Lecture 3: warming trend from the NASA GISTEMP record, and the short-window trick."""
import os
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
d = np.loadtxt(os.path.join(here, "data", "gistemp.csv"), delimiter=",", skiprows=2)


def trend(first, last):
    w = d[(d[:, 0] >= first) & (d[:, 0] <= last)]
    slope, start = np.polyfit(w[:, 0], w[:, 1], 1)
    return slope * 10                 # per year -> per decade


# test on data with a known answer first
assert abs(np.polyfit([0, 1, 2], [0.0, 0.1, 0.2], 1)[0] - 0.1) < 1e-9

print(f"1996-2025: {trend(1996, 2025):+.2f} C per decade")
print(f"2016-2021: {trend(2016, 2021):+.2f} C per decade (short window: noise, not climate)")

y2024 = d[d[:, 0] == 2024][0, 1]
for a, b in ((1951, 1980), (1991, 2020), (1880, 1909)):
    base = d[(d[:, 0] >= a) & (d[:, 0] <= b), 1].mean()
    print(f"2024 compared with {a}-{b}: {y2024 - base:+.2f} C")
