"""Lecture 2: the bare-Earth temperature and a small farm in CO2 equivalent."""
SIGMA = 5.670e-8                      # Stefan-Boltzmann constant, W/m2/K4
absorbed = 340 * (1 - 0.29)           # average sunlight times the share that is not reflected
bare = (absorbed / SIGMA) ** 0.25 - 273.15
print(f"Absorbed {absorbed:.0f} W/m2, Earth without greenhouse gases: {bare:.0f} C")

GWP100 = {"CO2": 1, "CH4": 28, "N2O": 273}      # IPCC, 100 years (AR5 for CH4, AR6 for N2O; AR6 CH4 = 27.9)
farm = {"CO2": 50, "CH4": 1, "N2O": 0.01}       # tonnes per year, invented example
total = sum(t * GWP100[g] for g, t in farm.items())
for g, t in farm.items():
    print(f"{g}: {t} t x {GWP100[g]} = {t * GWP100[g]:.1f} t CO2e")
print(f"Total: {total:.1f} t CO2e")
