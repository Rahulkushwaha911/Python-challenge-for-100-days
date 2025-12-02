"""Static methods in Python are methods that belong to a class rather than an instance of the class. They are defined using the @staticmethod decorators and do not have access to the instance of the class(i,e. self).They are called on the class itself,not on an instance of the class.Static methods are often used to create utility functions that don't need access to instance data"""
#Sample program to demonstrate the concept of the static methods in python
"""The method can be called on the class itself,without the need to create the object of the class."""
class Math:
    def __init__(self,num):
        self.num=num
    def addToNum(self,n):
        self.num=self.num+n
        
    @staticmethod
    def add(a,b):
        return a+b
result=Math.add(4,5)
print(f"The sum of the two numbers is {result}")
a=Math(45)
print(a.num)
a.addToNum(5)
print(a.num)
a.addToNum(5)
print(a.num)