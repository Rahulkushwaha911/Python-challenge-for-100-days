"""Operator overloading in python programming
"""
#Operator Overloading is a feature in python that allows developer to redefine the behaviour of mathematical and comparisonal operators for custom data types.
#Why do you need Operator Overloading?
#==>Operator overloading allows you to create more readable and intuitive code.For instance,consider a custom class that represents a pint in 2D space. You could define a method called 'add' to add two points together, but using the  + operator makes the code more concise and readable
#Here is a sample program to denmonstrate the concept of operator Overloading
class Vector:
    def __init__(self,i,j,k):
       self.i=i
       self.j=j
       self.k=k
    def __str__(self):
       return f"{self.i}i + {self.j}j + {self.k}k"
    def __add__(self,x):
       return Vector(self.i+x.i,self.j+x.j,self.k+x.k)
v1=Vector(3,4,5)
print(v1)
v2=Vector(2,4,4)
print(v2)
print(v1+v2)
