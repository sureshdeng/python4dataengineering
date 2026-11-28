nums = [3,1,2]
print(sorted(nums))
print(nums.sort())


print("sorting with key")
words = ["banana", "apple", "cherry", "orng"]
print(sorted(words))
print(sorted(words, key=len))# soting based on the length of the word
print(sorted(words, key=len, reverse=True))# soting based on the length of the word and the descending order

nums = [-3,-3,-5, 1,2,3,4,5,43,45]
print(sorted(nums, key=abs))



#pattern 3: sort dicts/record by a field

users = [
        {"id": 3, "name": "Cleo", "age": 25},

        {"id": 1, "name": "Ana", "age": 32},
        {"id":2, "name": "Suresh", "age":25},
        ]
print(sorted(users, key=lambda u: u["age"] ))
print(sorted(users, key=lambda u: u["age"], reverse=True))
# using lambda because key need a functiton , but u["age"] isn't a function its an expressin
# a lambda wraps it into a tiny function


# pattern 4: Sorb by multiple fields (tuple key)
records = [
        {"name":"Ana", "score":90, "age": 25},
        {"name":"suresh", "score":99, "age":20},
        {"name":"mahesh", "score":9, "age":9},
        {"name":"anila", "score":9.9, "age":34},
        {"name":"anjila", "score":80, "age":22},
        {"name":"manjita", "score":96, "age":28},

        ]

print(sorted(records, key=lambda r: (-r["score"],-r["age"])))

# sort by a field , descending
print(sorted(records, key=lambda r: r["age"], reverse=True))

fruits = ["apple", "Banana", "cherry"]
print(sorted(fruits))
print(sorted(fruits, key=str.lower))


# sort a dict's items by value
count = {"a":3, "b":1, "c":2}
print(count)
print(sorted(count.items(), key=lambda kv: kv[1], reverse=True))
from collections import Counter
Counter(count).most_common()


# using itemgetter for cleaner than lambda for fields
from operator import itemgetter
print(sorted(users, key=itemgetter("age")))
print(sorted(records, key=itemgetter("score", "age")))

# sorting by fields(s) --> itemgetter( fast, clean)
# sorting by computed value --< scoer, len(name)) -> use lambda

## Excercise
logs = [
    {"level": "INFO",  "service": "auth",     "duration": 120},
    {"level": "ERROR", "service": "payments", "duration": 1500},
    {"level": "INFO",  "service": "search",   "duration": 300},
    {"level": "ERROR", "service": "auth",     "duration": 800},
    {"level": "WARN",  "service": "payments", "duration": 500},
]


#1. sort logs by duration ascending
from operator import itemgetter
print(sorted(logs, key=itemgetter("duration"),reverse=False))
print("dsort by service(A-Z) then duration descending within each service")
#2. sort by service(A-Z) then duration descending within each service.
print(sorted(logs, key=lambda r: (r["service"], -r["duration"])))
print("the three slowest log")
from collections import deque
slowest = sorted(logs, key=itemgetter("duration"), reverse=True)
print(slowest[0])
