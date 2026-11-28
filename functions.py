def greet(name, greeting="hello"):
    return f"{greeting}, {name}!"

greet("Suresh")
print(greet("Suresh","hi"))



print(greet(greeting="hi", name="suresh"))


def append_to(element, target=[]):
    target.append(element)
    return target


print(append_to(1))


def append_to(element, target=None):
    if target is None:
        target = []
    target.append(element)
    return target

print(append_to(123,23,23))