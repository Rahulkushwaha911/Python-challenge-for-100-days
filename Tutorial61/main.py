"""Inheritance in python:
When a class derives from the another class. The child class will inherit all the public and protected properties and methods from parent class.In addition, it can have its own properties and methods,this is called as ingeritance."""
class Employee:
    def __init__(self,name, id):
        self.name=name
        self.id=id
    def ShowDetials(self):
        print(f"{self.name} has id= {self.id}")
#Derived class from the Employee class
class programmer(Employee):
    def showLanguage(self):
        print("The default language is Python.")
e1=Employee("Rahul",100)
e1.ShowDetials()
#The important things is that we cannot apply the methods of progrmmer on object of the Employee
e1.showLanguage()#Generates the error 

#creating another object
e2=Employee("Sangita",400)
e2.ShowDetials()
#creating another object 
e3=programmer("Hari",403)
e3.showLanguage()
e3.ShowDetials()
"""Different types of inheritance in python are:
1.Single Inheritance
2.Mutiple Inheritance
3.Multilevel Inheritance
4.Hierarchical Inheritance
5.Hybrid Inheritance"""

