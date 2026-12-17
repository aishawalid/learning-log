# function that returns true or false; function takes a list of numbers and returns how many are even without using ln[]

numbers=(1,2,3,4,5,6,7,8)

def is_even(numbers):
    return numbers %2==0

def evennumbers(even):
    evennumberslist=[]
    for numbers in even:
     if is_even(numbers):
        evennumberslist. append (numbers)
        howmanynumbers=len(evennumberslist)
    return evennumberslist
   

evennumberslist=evennumbers(numbers)
print(evennumberslist)
howmanynumbers=len(evennumberslist)
print(howmanynumbers)
#print outside of function

#
















# def count_even(placeholder): ##
 #   x=0 #numberofeven
  #  for number in placeholder:
   #     if is_even(number):
    #        x+=1
    #return x

#howmanynumbers=len(evennumberslist)
#print(howmanynumbers)
