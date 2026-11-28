x = "global"
print("Global x:", x)
def outer():
    x = "nonlocal"
    print(x)

    def inner():
        x = "local"
        print(x)

    inner()

outer()

print("################################################")
count =  0
def increment():
    global count # binds to the module-level variable
    count +=1 


def counter_factory():
    num = 0
    def step():
        nonlocal num # binds to the enclosing function's variable
        num += 1
        return num
    return step


print(counter_factory()())

print("================================================")
print("Variable Arguments *args vs **kwargs")

def show_details(*args, **kwargs):
    print("args(tuple):", args)
    print("kwargs(dict):", kwargs)



show_details(1,2,3,4,5, status="active", name="suresh", age=30)
#args: (1,2,3)
#kwargs: {'status': 'active', 'name': 'suresh', 'age': 30}


#complete parameter ordering 
#python enforces this strict order when defining function paramenters
# Starndart -> *args -> keyword-only => **kwars




print("================================================another one ")
def configure(host, port=8080, *tags, verbose=False, **metadata):
    print("host:", host)
    print("port:", port)
    print("tags:", tags)
    print("verbose:", verbose)
    print("metadata:", metadata)
    print("metadata keys:", metadata.keys())
    print("metadata values:", metadata.values())
    print("metadata items:", metadata.items())
    print("metadata key value:", metadata["env"])


configure("localhost", 9090, "tag1", "tag2", verbose=True, env="production", version="1.0")


print("================================================")
point = (10,30)
options = {"timeout": 30, "retries":3}
print("point:", point)
print("options:", options["timeout"])

print("================================================")
print("comprehensions")

print("List Comprehension")
squares = [x**2 for x in range(100) if x%2 == 0]
print("squares:", squares)
print(len(squares))

names = ["Alice", "Bob", "Charlie", "David"]
length_map = {name: len(name) for name in names}
print("length_map:", length_map)


words = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape", "honeydew", "kiwi", "lemon", "mango", "nectarine", "orange", "papaya", "quince"]
# Filter words with length greater than 5 and create a new list
length_word_maps = {word: len(word) for word in words if len(word) > 5}
print("length_word_maps:", length_word_maps)


district_of_nepals = ["Kathmandu","Lalitpur","Makawanpur","dang","Dhading","Kaski","Bajura","Jhapa"]
district_lenght_map = {district:len(district) for district in district_of_nepals if len(district)>=4}
print(district_lenght_map)


print("===================================================")
matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(matrix)
flattened = [item for row in matrix for item in row]
print(flattened)

print("===================================================")
#evaluated immediately into memeory
list_comp = [x*2 for x in range(10_000_000)]
#Evaluated lazily on iinteraction(near-zero initial memory):
gen_exp = (x*2 for x in range(10_000_000))
print(next(gen_exp))# 0
print(next(gen_exp)) #2
