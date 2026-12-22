from random import *

cgrn = randint(1, 50)
count = 0

while True:

    ugn = int(input("Guess a Number: "))
    count = count + 1

    if cgrn == ugn:
        print("Correct Guess!")
        print("Total Tries:", count)
        break

    elif ugn < cgrn:
        print("Too Low")

    else:
        print("Too High")