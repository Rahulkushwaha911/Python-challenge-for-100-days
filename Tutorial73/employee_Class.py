class employee:
    def __init__(self,name,occupation):
        self.name= name
        self.occupation=occupation
    def __str__(self):
        return (f"The name of the employee is {self.name} and occupation is {self.occupation}")  
    def __repr__(self):
        return f"employee('{self.name},{self.occupation}')"
    def __call__(self, *args, **kwds):
        print("Thanks for using this class. Give the parameter as name and occupation while creating class.")
    