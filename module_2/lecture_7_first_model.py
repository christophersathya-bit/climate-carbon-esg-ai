"""Lecture 7: First Python Model. Predict power use from temperature."""
import numpy as np

# Example 1: two days and a pencil
slope = (250 - 200) / (30 - 20)
print(f"By hand: {slope:.0f} kWh per °C, 26 °C -> {200 + 6 * slope:.0f} kWh")

# Example 2: five days and Python (invented data)
temp = [18, 20, 23, 26, 30]
power = [191, 202, 213, 232, 249]
slope, start = np.polyfit(temp, power, 1)
print(f"Python:  slope {slope:.1f}, start value {start:.0f}, 28 °C -> {slope * 28 + start:.0f} kWh")

# Example 3: from power to carbon, and the limit
factor = 0.7                             # kg CO2 per kWh, assumed; look up the value for your country
print(f"230 kWh -> {230 * factor:.0f} kg CO2")
print(f"5 °C -> {slope * 5 + start:.0f} kWh, but the model never saw a cold day. Do not trust it.")
