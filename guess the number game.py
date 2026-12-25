# guess the number game
# The program will generate a random number between 1 and 100 and the user will have to guess it.
# The program will give hints if the user's guess is too high or too low.

import random

def guess_the_number () :
    lucky_number = random.randint (1,100)

    while True :
       user_no= int(input("Guess the number(1-100): "))

       if user_no == lucky_number:
        print("Congratulations! You guessed the number.")
        break

       elif (user_no < lucky_number):
        print("Your guess is too low. Try again.")

       else:
        print("Your guess is too high. Try again.")

print("THANK YOU FOR PLAYING THE GAME")

guess_the_number ()
