"""Lecture 10: Activity Data and Factors. Emissions = activity x factor, and the unit trap."""
# Rounded example factors in kg CO2 per unit. Look up the current value for your country and year.
activity = {"electricity, kWh": (10_000, 0.7), "diesel, liters": (500, 2.7), "natural gas, m3": (1_000, 2.0)}
total = 0
for name, (amount, factor) in activity.items():
    t = amount * factor / 1000           # kg -> tonnes
    total += t
    print(f"{name:18} {amount:>7,} x {factor} = {t:.2f} t CO2")
print(f"Total: {total:.2f} t CO2")

# The unit trap: the factor is given per MWh, but the bill is in kWh
kwh, kg_per_mwh = 10_000, 700
print(f"Wrong: {kwh * kg_per_mwh / 1000:,.0f} t   Right: {kwh / 1000 * kg_per_mwh / 1000:.0f} t")
