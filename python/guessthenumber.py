# code description: will try to write my own code to 
# try and guess the number without AI so far (unless i need to push to git)
# so far, the built in AI is helping by generating stuff but im trying to not rely on it
import random #library to generate random numbers
random_number= int(random.randint(1,100))
# print(random_number) used for testing
print("---------------------------------------------------")
number=input("*** guess the number between 1 and 100! ***  ") #asking user for input
print("---------------------------------------------------")
guesses=1
isinputanumber=bool(number.isdigit())

while not isinputanumber: # while user inputs something other than a number
    print("---------------------------------------------------")
    number=input("!! pls enter a valid whole number !!  ") # ask to reenter a number and recheck
    print("---------------------------------------------------")
    isinputanumber=bool(number.isdigit()) # if the user still doesnt input a number
while isinputanumber: # while user inputs a number
    # begin guessing game
    if int(number)==random_number: 
       print("---------------------------------------------------")   
       print("---------------------------------------------------")
       if guesses==1:
        print(f"!! the random number was {random_number} and you found it in 1 guess!!")
       else:
        print(f"!! the random number was {random_number} and you found it in {guesses} guesses!!")
       print("---------------------------------------------------")
       print("---------------------------------------------------")
       break

    else: # if number is not equal to the random number
            if int(number) not in range(1,101):
                print("---------------------------------------------------")
                print("!! pls enter a number between 1-100 !!  ")
                number=input("! guess again !  ") # ask for another guess then check every guess if it is a number
                print("---------------------------------------------------")
                isinputanumber=bool(number.isdigit())
                while not isinputanumber: # while user inputs something other than a number
                 number=input("!! pls enter a valid whole number !!  ") # ask to reenter a number and recheck
                 isinputanumber=bool(number.isdigit()) # if the user still doesnt input a number    

            elif int(number)>random_number:
                 print("---------------------------------------------------")
                 print("!! number is greater than random number !!  ")
                 number=input("!! guess again !!  ") # ask for another guess then check every guess if it is a number
                 print("---------------------------------------------------")
                 isinputanumber=bool(number.isdigit())
                 while not isinputanumber: # while user inputs something other than a number
                      number=input("!!  pls enter a valid whole number  !!  ") # ask to reenter a number and recheck
                      isinputanumber=bool(number.isdigit()) # if the user still doesnt input a number
                 guesses+=1
                
            elif int(number)<random_number:
                 print("---------------------------------------------------")
                 print("!! number is less than random number !!  ")
                 number=input("!! guess again !!  ") # ask for another guess then check every guess if it is a number
                 print("---------------------------------------------------")
                 isinputanumber=bool(number.isdigit())
                 while not isinputanumber: # while user inputs something other than a number
                  number=input("!! pls enter a valid whole number !!  ") # ask to reenter a number and recheck
                  isinputanumber=bool(number.isdigit()) # if the user still doesnt input a number
                 guesses+=1

print("thank you for playing")
# AI used to figure out the structure of loops mostly and to help work on the condition if the user inputs something
# other than a whole number midgame 
# wrote pseudocode first
# # while user inputs something other than a number
    # ask to reenter a number and recheck
    # if the user still doesnt input a number, ask again
# while user inputs a number
    # begin guessing game
    # check if the number is equal to the random number
    # if number == random number, print correct and break
    #else
        #while user inputs something other than a number, ask for a number again
        #check if user inputed a number
        #int(number)
        #if number not in range (1,101)
        #print not in range and ask for a number
        #if number is greater than random number, print too high
        #ask for another guess then check every guess if it is a number, if not ask for a number again
        #if number is less than random number, print too low
        #ask for another guess then check every guess if it is a number, if not ask for a number again
        #if number is equal to random number, print correct and break
