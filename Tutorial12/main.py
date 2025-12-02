# String Slicing and Operation on String 
# To find the length of the string we use built in function 
name ="Rahul is a good boy."
print(len(name))
#Slicing concept of the string
print(name[:len(name)])
print(name[:5])#the last value is exclusive in slicing of the string
"""A string is essentially a sequence of character also called an array. Thus we can access the elements of this array."""
#Negative indexing in the slicing of the string
fruits="Apple"
print(fruits[-3:len(fruits)-1])
#The code below is equivalent to the above ones 
print(fruits[-3:-1])
"""Here we can conclude that negative indexing can easily be understood using len(variable)-(value of negative index)"""
# Fllowing examples helps to understand the concept quie well manner
nm="Harry"
print(nm[-4:-2]+'\n')
for i in nm:
    print(i)