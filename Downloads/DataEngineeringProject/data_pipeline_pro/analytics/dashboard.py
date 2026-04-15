import matplotlib.pyplot as plt
from collections import Counter

events = []

with open("../storage/output.csv", "r") as f:
    for line in f:
        events.append(line.split(",")[1])

count = Counter(events)

plt.bar(count.keys(), count.values())
plt.title("Event Distribution")
plt.xlabel("Event Type")
plt.ylabel("Count")

plt.show()
