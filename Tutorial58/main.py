#Constructor in python
"""A constructor is a special method in a class used to create and initialize an object of a class.There are different type of constructors. Constructor is invoked when the object of class is created.

A constructor is a unique function that gets called automatically when an object is created of a class.The main purpose of constructor is to initialize or assign vaues to the data members of that class. It cannort return any value other than None."""
# The syantax of the constructor in python (Defualt constructor)
def __init__(self):
    pass
#A sample program to demonstrate the concept of the constructor(Parmeterized constructor)
class person:
    def __init__(self,name,occupation):
        self.name=name
        self.occupation=occupation
    def info(self):
            print(f"{self.name} is {self.occupation}")
#creating a object
a=person("Rahul","Devloper")
b=person("Sangita","HR")
a.info()
b.info()
#There are two types of constructor in python programming 
"""
1.Parameterized Constructor
2.Default Constructer"""
# The examples of the both constructor is above in the code format

        