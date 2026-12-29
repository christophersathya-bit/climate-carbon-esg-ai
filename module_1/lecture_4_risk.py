"""Lecture 4: crop loss, flood risk and a very small decision tree."""
harvest = 10 * 5
lost = harvest * 0.12
print(f"Lost harvest: {lost:.0f} t = ${lost * 200:,.0f}")
print(f"Expected flood loss: ${0.10 * 20000:,.0f} per year")
print(f"At least one flood in 10 years: {1 - 0.9 ** 10:.0%}")

# height above the river (m), rain (mm per day), flooded?   invented data
villages = [(2, 180, 1), (3, 210, 1), (4, 170, 1), (5, 190, 1), (7.6, 230, 1),
            (7.0, 205, 0), (8.8, 120, 0), (3, 90, 0), (10.6, 165, 0), (6.2, 110, 0)]
for limit in (6, 8):
    says = [h < limit and r > 150 for h, r, _ in villages]
    right = sum(s == bool(f) for s, (_, _, f) in zip(says, villages))
    missed = sum(bool(f) and not s for s, (_, _, f) in zip(says, villages))
    alarms = sum(s and not f for s, (_, _, f) in zip(says, villages))
    print(f"Line at {limit} m: {right} of 10 right, {missed} missed, {alarms} false alarm")
