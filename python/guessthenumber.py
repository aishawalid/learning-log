# code description: will try to write my own code to 
# try and guess the number without AI so far (unless i need to push to git)
import random

random_number= int(random.randint(1,100))

number=input("guess the number!  ")

if number.isdigit() == 1:
  number=int(number)
  if int(number) == random_number:
        print(f"correct! the random number was {number}")
  else:
    while number != random_number:
     if int(number) > int(random_number):
       print(f"{number} is greater than the number")
       number=input("guess the number!  ")
     elif int(number) < int(random_number):
       print(f"{number} is less than the number")
       number=input("guess the number!  ")
     else:
       print(f"{number} is the number!")
       break

    
while number.isdigit() ==0:
    print("pls enter a number")
    print(f"{number} is not a number")