from collections import defaultdict, Counter
people  = [
        { "level":"INFO","msg":"working"},
        { "level":"INFO","msg":"working"},
                { "level":"INFO","msg":"working"},
                       { "level":"INFO","msg":"working"},
               { "level":"INFO","msg":"working"},
               { "level":"INFO","msg":"working"},
               { "level":"INFO","msg":"working"},
               { "level":"INFO","msg":"working"},
               { "level":"INFO","msg":"working"},
               { "level":"INFO","msg":"working"},
               { "level":"INFO","msg":"working"},
               ]
print(people)
levels = defaultdict(list)
for p in people:
    levels[p["level"]].append(p["msg"])
print(levels)

