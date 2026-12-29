"""Lecture 1: weather versus long-term averages."""
from math import erf, sqrt

above = lambda z: 0.5 * (1 - erf(z / sqrt(2)))   # share of days more than z spreads above the average

days = 30 * 31
print(f"One day, 6 degrees above normal, moves a {days}-day average by {6 / days:.4f} degrees")

spread, limit, shift = 3.0, 6.0, 3.0
before, after = above(limit / spread), above((limit - shift) / spread)
print(f"Extreme days: {before:.1%} before, {after:.1%} after the shift ({after / before:.1f} times more)")
