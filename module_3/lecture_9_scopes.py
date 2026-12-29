"""Lecture 9: Scopes One, Two and Three. Sort invoices with one question: who burns the fuel?"""
# A small invented bakery: invoice -> who burns the fuel
invoices = (["gas for the oven"] * 2 + ["diesel, own van"] * 2 + ["electricity"] * 3
            + ["flour"] * 4 + ["sugar"] * 2 + ["bags"] * 2 + ["hired truck"] * 3 + ["waste"] * 2)
who = {"gas for the oven": "you", "diesel, own van": "you", "electricity": "energy supplier"}
scope = {"you": 1, "energy supplier": 2}

count = {1: 0, 2: 0, 3: 0}
for i in invoices:
    count[scope.get(who.get(i, "somebody else"), 3)] += 1
print("Invoices per scope:", count, "total", sum(count.values()))

tonnes = {1: 3, 2: 7, 3: 10}             # example emissions in one month
total = sum(tonnes.values())
for s, t in tonnes.items():
    print(f"Scope {s}: {t} t = {t / total:.0%}")
