"""Discussing about the class variables and instance variables
"""
#Sample program to demnonstrate the concept of the instance and class variables
class employee:
    #Creating the class variable
    company_name="Apple"
    No_of_employee=0
    def __init__(self,name):
        self.name=name
        self.raise_amount=0.3
        employee.No_of_employee+=1
    def ShowDetials(self):
        print(f"The name of the employee is {self.name} in the {self.company_name} Company of the size {self.No_of_employee} and the raise amount is {self.raise_amount} \n")
e1=employee("Rahul")
e1.ShowDetials()
e2=employee("Sangita")
e2.company_name="apple India"
e2.raise_amount=0.2
e2.ShowDetials()
employee.company_name="Google"
e3=employee("Hari")
e3.ShowDetials()
"""Class Variable:
Class variables are defined at the class level and are shared among all instances of the class.They are defined outside of any method and are usually used to store information that is common to all instances of the class."""
"""Instance Variable:
Instance variables are defined at the instance level and are unique to each instance of the class. They are defined inside the init method and are usually used to store information that is specified to each instance of the class.
"""

        