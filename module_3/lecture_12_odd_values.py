"""Lecture 12: Spotting Odd Meter Values. An alarm for strange months, and why the median is safer."""
import numpy as np

kwh = np.array([9800, 10300, 9600, 10100, 10500, 9400, 13000, 9900, 10600, 9700, 10200, 9900])
normal, spread = 10000, 500              # from older data
score = abs(kwh - normal) / spread
for i in np.where(score > 3)[0]:
    print(f"Month {i + 1}: {kwh[i]:,} kWh, {score[i]:.0f} spreads away. Ask why!")

year = np.array([10_000] * 11 + [100_000])        # somebody typed one zero too many
print(f"Average: {year.mean():,.0f}   Median: {np.median(year):,.0f}")
