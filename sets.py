#a set is a collection of unique items no duplicates, no order and makes it perfect for dedupe.

nums = [1,2,3,3,3,2,1]
unique = set(nums)
print(unique)
print(list(unique))


def dedupe_ordered(items):
    seen = set()
    result = []
    for x in items:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result


print(dedupe_ordered(["q","w","we","w","q","w","e","w","w","e"]))
print(list(dict.fromkeys(["q","w","we","w","q","w","e","w","w","e"])))


### Deduplicate record by id
users = [
        {"id":1, "name":"suresh"},
        {"id":2, "name":"suman"},
        {"id":2, "name":"suman"},
        {"id":3, "name":"suresh"},
        {"id":2, "name":"suman"},
        {"id":3, "name":"suresh"},
        {"id":3, "name":"suresh"},
        {"id":2, "name":"suman"},
        {"id":2, "name":"suman"},
        {"id":2, "name":"suman"},
        {"id":4, "name":"suresh"},
        {"id":3, "name":"suresh"},
        {"id":2, "name":"suman"},
        {"id":4, "name":"suman"},
        ]
seen = set()
unique_users = []
for u in users:
    if u["id"] not in seen:
        seen.add(u["id"])
        unique_users.append(u)

print(unique_users)

## keeping the last instead of first
seen = set()
result = []
for u in reversed(users): # reversed the list
    if u["id"] not in seen:
        seen.add(u["id"])
        result.append(u)
print(result)

a = {"ana", "ben", "cleo"}
b = {"ben", "cleo", "dan"}
print("Intersection :", a&b) # intersection
print("union - all unique :", a|b)
print("difference : ", a-b)
print(" symmetric diffe in one but not both : ", a^b)



existing_ids = {1,2,3}
new_ids = {2,3,4,5}
to_insert = new_ids - existing_ids
print(to_insert)





ids = [101, 102, 103, 102, 101, 104, 103,106, 105, 107, 105, 103]
print("origional ids")
print(ids)
print("deduplicating")
print("without any order:", set(ids))
print("with order : ", list(dict.fromkeys(ids)))





unique_ids = dict.fromkeys(u["id"] for u in users)
print(list(unique_ids))

first_by_id = {}
for u in users:
    first_by_id.setdefault(u["id"], u) # keep the first occurance

print("by first occurance", first_by_id)

# rebuilding thhe list in order
deduped = [first_by_id[i] for i in unique_ids]
print("deduplicated data: ", deduped)
print("standarded good thing to knnow these concepts :  ")

