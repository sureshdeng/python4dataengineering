words = ["apple", "banana", "apple", "cherry", "banana", "apple"]

counts = {}

for word in words:
    if word not in counts:
        counts[word] = 0
    counts[word] += 1

print(counts)
#using collections
from collections import Counter
counts = Counter(words)
print(type(counts))
print("counts: ",counts)


people = [
        {"name": "Ana", "dept": "eng"},
        {"name":"Ben","dept":"sales"},
        {"name":"Cleo","dept":"eng"},
        {"name":"Dan","dept":"sales"},
        ]

by_dept = {}
for p in people:
    dept = p["dept"]
    if dept not in by_dept:
        by_dept[dept]=[]
    by_dept[dept].append(p["name"])

print(by_dept)

people = [
        {"name": "Ana", "dept": "eng"},
        {"name":"Ben","dept":"sales"},
        {"name":"Cleo","dept":"eng"},
        {"name":"Dan","dept":"sales"},
        {"name":["suresh","rabindra","rajindra","ramesh","rahul"], "dept":"marketing"},
        ]
from collections import defaultdict
by_dept = defaultdict(list)
for p in people:
    by_dept[p["dept"]].append(p["name"])

print(by_dept)

sizes = {dept: len(names) for dept, names in by_dept.items()}
print(sizes)


logs = [
        {"level":"INFO", "service":"auth", "msg":"login ok"},
        {"level":"ERROR", "service":"payments", "msg":"timeout"},
        {"level":"INFO", "service":"auth", "msg":"logout"},       
        {"level":"ERROR", "service":"auth", "msg":"bad token"},
        {"level":"WARN", "service":"payments", "msg":"slow query"},
        {"level":"ERROR", "service":"payments", "msg":"timeout"},
        {"level":"INFO", "service":"search", "msg":"query ok"},       
        ]


dicts = defaultdict(list)
for l in logs:
    dicts[l["level"]].append(l['msg'])
sizes = {level: len(msg) for level, msg in dicts.items()}
print(sizes)
print(dicts)
group_by_services = defaultdict(list)
for service in logs:
    group_by_services[service["service"]].append(service["msg"])
print(group_by_services)
print({key:len(data) for key,data in group_by_services.items()})


counts = Counter(log["level"] for log in logs)
print(counts)
info = counts["INFO"]
print(info)


# applying filter to counts
wanted = {"INFO","ERROR"}
counts = Counter(log["level"] for log in logs if log["level"] in wanted)
print(counts)
# got this in a good way
print(counts.most_common(2))

