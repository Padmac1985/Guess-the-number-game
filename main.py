
#Write a Python Program to create a Guess the number game. 
#You can use different modules and functions to create this game. 
#Every time the user guesses wrong, drop a hint. You can drop additional hints as well.

import random

y = random.randint(1, 200)



while True:
   x = int(input("Enter a number from 1 to 200: "))
   if x < 1 and x > 200:
      print("Please enter a number within range of 1 to 200! ")
      continue
   if x < y:
      print("Your number is too low! Enter a higher number! ")


   elif x > y:
      print("Your number is too high! Enter a lower number! ")

   else:
      print("Good Job! You have guessed the number correctly! ")
      break
      







