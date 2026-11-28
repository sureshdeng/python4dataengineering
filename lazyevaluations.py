fruits = ["apple","banana","cherry","date","elderberry","fig","grape"]
short_fruits=(fruit for fruit in fruits if len(fruit) <=5)
loud_fruits = (fruit.upper() for fruit in short_fruits)

labeled_fruits  =(f"FRUIT: {fruit}" for  fruit in  loud_fruits)

print("All three steps defined. no work yet")
print(labeled_fruits)
