"""Access Specifiers/Modifiers:
Access modifiers in python programming are used to limit the access of class variables and class methods outside of class while implementing  the concepts of the inheritance."""

"""Types of Acess Specifiers:
1.Public access specifiers
2.Private access specifiers 
3.Protected specifiers"""
#Sample program to demonstrate the private access specifiers 
class employee:
    def __init__(self,name):
        self.__name=name
#Creating an object of employee
e1=employee("Rahul")
# print(e1._name) =>This gives error i.e, it cannot be accessed directly.This concept is called the concept of name mangling, there is no any specific acess specifiers in python
# It can be accessed indirectly as
print(e1._employee__name)
print(e1.__dir__())
"""Protected Access Modifier
"""
#Sample progrma to demonstrate the concept of the protected access modifiers
class Student:
    def __init__(self,name):
        self._name=name
class subject(Student):
    pass
obj=Student("Tanuj")
print(obj._name)
print(dir(obj))
#Note that these access specifiers are just the convention to use them as access modifiers

        

    
