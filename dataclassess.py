from dataclasses import dataclass, field, asdict


"""
user = {"id":1, "name": "Ana", "age": 32}
print(user["name"])
no validation, no structure no docs hard to tell what fielda record should have
for pipeline records, this fragility adds up.
dataclasses fixes this issues

"""

@dataclass
class User:
    id: int
    name: str
    age: int

u = User(id=1, name="Suresh", age=32)

print(u)
print(u.name)
print(type(u))

""" from this above code we get
__init__ (no boilerplate)
__repr__(nice printing)
__eq__ compare by value) User(1,"Ana",32) == User(1,"Ana",32) → True)
type hints that document the shape
"""
#defaults

@dataclass
class Config:
    host: str = "localhost"
    port: int = 5432
    retries: int = 3

Config() # uses all defaults
Config(port=5433) # override one
print(Config.host, Config.port, Config.retries)

@dataclass
class Batch:
    rows: list = field(default_factory=list) # default_factory makes a fresh list per instance


# converting to/from dicts
@dataclass
class User:
    id: int
    name: str

u = User(1, "Suresh")
asdict(u)
User(**{"id":1, "name":"Anjila"})

## frozen=True for immutability

@dataclass(frozen=Tue)
class point:
    x: int
    y: int

p = Point(1,2)
p.x = 5 # FrozenInstance Error
"""
Frozen dataclasses are hashable → usable as dict keys / set members. Great for dedupe keys and config.
"""

