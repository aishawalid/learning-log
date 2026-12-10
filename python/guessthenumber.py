# code description: will try to write my own code to 
# try and guess the number without AI so far (unless i need to push to git)
# so far, the built in AI is helping by generating stuff but im trying to not rely on it
import random #library to generate random numbers
random_number= int(random.randint(1,100))
number=input("guess the number between 1 and 100!  ") #asking user for input

if int(number) != random_number:
  while number != random_number:
   i=0
   if number.isdigit() == 0:
      print("pls enter a whole number")
      print(f"{number} is not a number")
      number=input("guess the number!  ")
      i=+1
   elif int(number) > int(random_number):
     print(f"{number} is greater than the number")
     number=input("guess the number!  ")
     i=+1
   elif int(number) < int(random_number):
     print(f"{number} is less than the number")
     number=input("guess the number!  ")
     i=+1
   elif int(number) == random_number:
      print(f"correct! the random number was {number}")
      break
   # might add more condtions later like if number isn't in range, if number is a decimal
   # also need to work on the way it looks in the terminal, maybe add some colors or something
else:
  print(f"correct! the random number was {number}")
print(f"number of guesses: {i}")
  
  
   
   

    

