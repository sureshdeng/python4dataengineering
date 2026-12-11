

#part 1
#type hints are labels on variables, parameters and return valued , 
# theey dont change how python runs
def greet(name: str) -> str:
    return f"Hi {name}"

#list[str] -> list of a string
names: list[str] = ["Ana", "Ben"]
scores: list[int] = [90, 85]
rows: list[dict] = [{"id":1}, {"id":2}]

matrix: list[list[int]] = [[1,2],[3,4]]

counts: dict[str, int] = {"apple":3, "banana":2}
by_service: dict[str, list[str]] = {"auth": ["login", "logout"]}

#dict[k,v] = key type first , value type second

# ttuple of fixed shape
point: tuple[int, int] = (3,2)
row: tuple[str, int, float] = ("Ana", 322, 1.75)

print(f"Row: {row}")

