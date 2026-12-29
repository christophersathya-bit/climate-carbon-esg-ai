"""Lecture 8: Catching Hallucinations and Bias. Score ten claims, then measure every group."""
claims = {
    "CO2 absorbs infrared": True,
    "Methane lasts about 12 years in the air": True,
    "Volcanoes emit more CO2 than people": False,            # people: about 100 times more (USGS)
    "The sea level is rising": True,
    "The ozone hole is the main cause of warming": False,    # a different problem
    "Cows release methane": True,
    "Forests store carbon": True,
    "Burning coal releases CO2": True,
    "The Arctic warms faster than the average": True,
    "Water vapor is a greenhouse gas": True,
}
right = sum(claims.values())
print(f"{right} of {len(claims)} claims are correct = {right / len(claims):.0%}")

# Bias: one average can hide a whole group (invented test of an AI that reads electricity bills)
groups = {"city": (86, 90), "villages": (4, 10)}             # correct, total
ok, total = (sum(v[i] for v in groups.values()) for i in (0, 1))
print(f"All bills: {ok / total:.0%} correct")
for name, (c, n) in groups.items():
    print(f"  {name}: {c} of {n} = {c / n:.0%}")
