from random import randint

gessnumber = int(input("Enter the gessnumber : "))
randomNumber = randint(1,6)

if gessnumber == randomNumber:
    print("You Won")
else:
    print("You Lost")
    print("Random Number Was :",randomNumber)