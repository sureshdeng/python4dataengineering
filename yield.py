def stepper():
    print("-> step 1 start")
    yield "A"
    print("-> step 2 start")
    yield "B"
    print("-> step 3 start")
    yield "C"
    print("-> finished")

#1.calliiiing the  functioni creates the generator : no print occurs yetkk
gen = stepper()

#2. fist next(): runs untiiiiil  the first 'yeld' 
first = next(gen)
#prints: "-> sstep1 sstart"
#first receivessssss "A"
#3 the functiion freezes right here!

second = next(gen)
#prints -> step 2 start
#second receives "B"
#the function freezes again!

third = next(gen)
print(third)
#prints  -> step 3 start
# third receives "C"
#the funtionn freezes again 

fourth = next(gen)
# prints -> finished
# raises the excpet in the name of the godiiiiiiiiiiiiiiiiii

