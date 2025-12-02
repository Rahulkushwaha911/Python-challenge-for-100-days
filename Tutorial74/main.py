"""Method Overriding Concept in Python:
Method overriding is a poweful feature in object oriented proframmi g tha allows you to redefine a method in a derived class. The method in the derived class is said to override the method in the base class. When you create an instace of the derived class and call the overridden method, the version of the method in the derived class is executed,rather than the version in the base class."""
#Sample program to demonstrate the overriding concept in python programming
class Shape:
    def __init__(self,x,y):

        self.x=x
        self.y=y

    def area(self):
        return self.y*self.x

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
        
    def area(self):
        return 3.14*self.radius *self.radius

    
rectangle_area=Shape(3,4)
print(rectangle_area.area())
circle_area=Circle(5)
print(circle_area.area())

