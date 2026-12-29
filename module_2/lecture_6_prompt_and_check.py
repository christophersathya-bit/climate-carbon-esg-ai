"""Lecture 6: Prompting a Chatbot Well. Build a four-part prompt, then check the answer yourself."""
emissions, tax, cut = 1000, 30, 400      # tonnes per year, $ per tonne, tonnes (example values)

prompt = "\n".join([
    "You are a carbon accountant.",                                       # role
    "Calculate the yearly carbon tax for one factory.",                   # task
    f"It releases {emissions:,} t. The tax is ${tax} per tonne.",         # data
    "Show each step in a small table.",                                   # format
    "List your assumptions, and tell me what is missing.",
])
print(prompt, "\n")

today = emissions * tax
after = (emissions - cut) * tax
print(f"Correct answer today:    ${today:,}")
print(f"After cutting {cut} t:     ${after:,}")
print(f"Tax saved per year:      ${today - after:,}")
