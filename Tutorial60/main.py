"""Getters in python are methods that are used to access the valuses of an object's properties.They are used to return the value of a specific property and are typically defined using the @property decorator. 
"""
#Sample program to understand the concept of the getters in python 
class demo:
    def __init__(self,vlaue):
        self.value=vlaue
    @property
    def get(self):
        return self.value
    #setter 
    @get.setter
    def get(self,new_value):
     self.value=new_value

a=demo(89)
#Using the setter to update the value of the class instance 
a.get=39

print(a.get)
"""Setter is important to note that the getters do not take anu parameters and we cannot set the value through getter methods.For that we need setter method which can be added by decorating method with @property_name.setter"""


        