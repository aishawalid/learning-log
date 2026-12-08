# code description: will try to write my own code to 
# try and guess the number without AI so far (unless i need to push to git)
import random

random_number= random.randint(1,100) 

number=input("guess the number!  ")
hehe=type(number)

if hehe is int: # problems with type casting, logic for guessing was okay, still need to fix the conidtions for it not to work
   print("this is a number")
else:
   print("idk")
if type(number) is int:
    print("your number ")
    if number == random_number:
        print(f"correct! the random number was {number}")
    while number != random_number:
     if number > random_number:
        print(f"{number} is greater than the number")
        number=input("guess the number!  ")
     elif number < random_number:
        print(f"{number} is less than the number")
        number=input("guess the number!  ")

    
if type(number) is not int:
    print("pls enter a number")
    print(number)
    if type(number) is int:
        print("nice)") 


