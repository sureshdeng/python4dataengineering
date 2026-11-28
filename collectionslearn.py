from collections import defaultdict
print("Learnign defaultdict, counter and deque")
print("defaultdict")

by_dept = defaultdict(list)
by_dept["eng"].append("Ana")
print(by_dept)
counts = defaultdict(int)
counts["eng"] += 1
print(counts)
