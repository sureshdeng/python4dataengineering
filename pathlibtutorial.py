from pathlib import Path
cwd = Path.cwd()
file = open(cwd/'slice.py','r')
print(file.read())

path = Path(__file__).parent.parent
file = path/'AssignmentSQL'/'answers_sureshtamang_taskE.sql'
data = open(file,'r')
print(data.read())
print(path.home())


print(Path(__file__).resolve())
print("hello this is me")
print("this is me from the newxt terminal ")
