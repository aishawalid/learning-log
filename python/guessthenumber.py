# code description: will try to write my own code to 
# try and guess the number without AI so far (unless i need to push to git)
# so far, the built in AI is helping by generating stuff but im trying to not rely on it
import random #library to generate random numbers
random_number= int(random.randint(1,100))
number=input("*** guess the number between 1 and 100! ***  ") #asking user for input
guesses=0

while number.isdigit() == 0:
      print("---------------------------------------------------")
      print(f"{number} is not a number")
      print("!! pls enter a whole number !!  ")
      print("---------------------------------------------------")
      number=input("guess the number!  ")
while int(number) != random_number:
    while number.isdigit() == 0:
      print("---------------------------------------------------")
      print(f"{number} is not a number")
      print("!! pls enter a whole number !!  ")
      print("---------------------------------------------------")
      number=input("guess the number!  ")
    if int(number) < 1 or int(number) > 100:
      print("---------------------------------------------------")
      print(f"{number} is not between 1 and 100")
      print("!! pls enter a number between 1 and 100 !!  ")
      print("---------------------------------------------------")
      number=input("guess the number!  ")

    elif int(number) > int(random_number):
      print("---------------------------------------------------")
      print(f"!! {number} is greater than the number !!  ")
      print("---------------------------------------------------")
      number=input("guess the number!  ")
      guesses+=1
    elif int(number) < int(random_number):
      print("---------------------------------------------------")
      print(f"!! {number} is less than the number !!  ")
      print("---------------------------------------------------")
      number=input("guess the number!  ")
      guesses+=1
    elif int(number) == random_number:
        print("---------------------------------------------------")
        print("---------------------------------------------------")
        print(f"!! correct! the random number was {number} !!")
        print("---------------------------------------------------")
        print("---------------------------------------------------")
        break
    else:
      print("---------------------------------------------------")
      print("---------------------------------------------------")
      print(f"!! correct! the random number was {number} !!")
      print("---------------------------------------------------")
      print("---------------------------------------------------")

print(f"number of guesses: {guesses}")
print("---------------------------------------------------")
  
  
#main issue is loop conditions, cant prevent user from writing in decimals or letters after the an actual number
#is guessed and game starts
   

    

