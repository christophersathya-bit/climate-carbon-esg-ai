"""Lecture 11: Extracting Numbers from Bills. One rule catches a wrong digit: end - start = usage."""
# What an AI read from three invented bills: file, start, end, usage in kWh
bills = [("bill_001.jpg", 4200, 5400, 7200),      # the paper says 1,200
         ("bill_002.jpg", 1000, 1860, 860),
         ("bill_003.jpg", 5400, 6550, None)]      # not readable: the AI wrote EMPTY

for photo, start, end, usage in bills:
    if usage is None:
        print(photo, "EMPTY -> a person looks at the photo")
    elif end - start != usage:
        wrong = usage - (end - start)
        print(f"{photo} ALARM: {end} - {start} = {end - start}, not {usage}. Error = {wrong * 0.7 / 1000:.1f} t CO2")
    else:
        print(photo, "ok")

by_hand, with_ai = 100 * 3, 4 * 3 + 20            # minutes, example values
print(f"100 bills: {by_hand / 60:.0f} hours by hand, {with_ai} minutes with AI and checks")
