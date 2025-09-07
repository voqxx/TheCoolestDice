import random as r
import time as t

print("This was made by @voqxx on GitHub!")


while True:
    def rolladice(low, high):
        return r.randint(low, high)
    
    
    #User Input
    print("(Type any non number to exit)")
    low = int(input("Please pick the lowest number for the dice: "))
    high = int(input("Please pick the highest number for the dice: "))

    rolls = int(input("How many times do you want to roll the dice? "))

    for _ in range(rolls):
        print(rolladice(low, high))
    t.sleep(2)

