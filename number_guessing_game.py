import random
number=random.randint(1,100)

print("Welcome to the game")
print("Guess the number between 1-100")

count=0
while True:
    guess=int(input("enter your guess"))
    count+=1

    if(guess>number):
      
      print("Too high! Think of a smaller number")
    elif(guess<number):
        print("Too low! Think of a larger number")
    else:
        print("You got it right!!")
        print("Total guesses",count)
        break

















