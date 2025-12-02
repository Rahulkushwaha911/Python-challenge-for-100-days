"""PYTHON CLASS METHOD:
In python,classes are a way to define custom data types that cans store data and define functiions that can manipulate that data.One type of function that can be defined within a class is  called "method".
"""
"""A class method is a type of method that is bound to the class and not the instance of the class.IN other words, it operates on the class as a whole, rather than on a specified instance of the class. Class methods are defined using the "@classmethod" decorator, followed by a function defination.The first argument is always "cls" which represents the class itself."""
#Sample program to demonstrate the  concept of the class method
class employee:
    company="Apple"
    def __init__(self,name):
        self.name=name
    def ShowDetials(self):
        print(f"The name of the employee is {self.name} and works in {self.company}")
    #Creatin the class method which the first argument as class rather than instance
    @classmethod
    def ChangeCompany(cls,new_company):
        cls.company=new_company
#creating the object of the class
e1=employee("Rahul")
e1.ShowDetials()
e1.ChangeCompany("Google")
e1.ShowDetials()
        
