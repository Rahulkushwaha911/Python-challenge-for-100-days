"""Class Mehthods as Alternative Constructor:
A class method belongs to the class rather than instance of the class. One common use case for class methods as alternative constructor is when you want to create the object from data that is stored in a different format, such as a string or a dictionary."""
# Sample program to demonstrate the use of class method as Alternative constructor
class Employee:
    def __init__(self, name,salary):
        self.name=name
        self.salary=salary
    #Classmethod as Alternative Constructor
    @classmethod
    def fromString(cls,string):
        name,salary=string.split(",")
        return cls(name,float(salary))
string="Ram,20000"
e=Employee.fromString(string)
print(e.name,e.salary)

e1=Employee("Rahul",300000)
print(e1.name,e1.salary)
