import random
a = int(input("Enter the lower bound of range of search : "))
b = int(input("Enter the upper bound of range of search : "))

target = random.randint(a,b)

while True:
    userChoice = int(input("Guess the target or Quit(Q) : "))
    if(userChoice=="Q"):
        break
    userChoice = int(userChoice)
    if(userChoice == target):
        print("Hurray!! You guessed it. The number is : ",userChoice)
        break
    elif(userChoice<target):
        print("Your number was too small...  Take a bigger Guess!!")
    elif(userChoice>target):
        print("Your number is too big .. Think Smaller...")

print("Game Over")
    