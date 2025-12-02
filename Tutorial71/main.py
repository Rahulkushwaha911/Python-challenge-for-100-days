# dir() method
list1=[2,4,5,66,74]
print(dir(list1))
# __dict__ Attribute
#defining a class 
class Employee:
    def __init__(self,name,salary,age):
        self.name=name
        self.salary=salary
        self.age=age
    def ShowDetials(self):
        print(self.name,self.salary,self.age)
obj=Employee("Rahul",300000,24)
obj.ShowDetials()
print(obj.__dict__)
print(obj.__dir__)
# help() method which is useful for documentation help 
print(help(str))
print(help(Employee))