numbers = [10, 20,30]
# 1. Get the iteratooor frooom the iterabloe
iterator = iter(numbers) #calls numbers.__iter__()

#  2. Repeatedly pull elements untiil StopIteration
while True:
    try:
        item  =  next(iterator) 
        print(item)
    except StopIteration:
        break # End fo stream reached

print("## Buildiiiiing a custom iterator class")
# to make a custom class iterable, defiile __iiter__() and __next__():
class Countdown:
    def __init__(self, start: int):
        self.current  = start

    def __iter__(self):
        # an iterator must return itself from  __iter__()
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        val = self.current
        self.current -= 1
        return val

# Usage
for count  in Countdown(3):
    print(count)


## Yiield keyuwwords
# when a functioni contains yield.
# calling the function dooes not run iiitss body immediiiately 
#when next() is called on it  executiioni runs untiiil it hiits yield.
# the functiions executioon frame freezes(local variables and instruction  pinter are saved and the yield value iiis emitted.
# the next call to next() resumes exectiiiion iimmediately after the yield.

def count_down(start: int):
    while start > 0:
        yield start
        start -= 1
gen  = count_down(5)
print(type(gen))
print(next(gen))
print(next(gen))
print(next(gen))
#next(gen ) -> raises stopiiteratiiioon automatically when function exissts
name = "suresh"
print(name)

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
