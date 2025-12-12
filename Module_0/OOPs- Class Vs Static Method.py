#Classmethod Vs Staticmethod in Python
class Employee:
    company_name = "TechCorp"

    def __init__(self, name, emp_id):
        self.name = name
        self.emp_id = emp_id

    @classmethod #Usually takes cls as first parameter same as self in instance method
    def get_company_name(cls):
        return cls.company_name

    @staticmethod
    def is_valid_emp_id(emp_id):
        return isinstance(emp_id, int) and emp_id > 0 and len(str(emp_id)) == 5
# Example usage
emp1 = Employee("John Doe", 12345)
print(f'Employee Name: {emp1.name}, Employee ID: {emp1.emp_id}')
print(f'Company Name: {Employee.get_company_name()}') # Calling class method
print(f'Is Employee ID valid? {Employee.is_valid_emp_id(emp1.emp_id)}') # Calling static method
print(f'Is Employee ID valid? {Employee.is_valid_emp_id("ABC123")}') # Calling static method with invalid ID

#Difference between class method and normal method is that class method takes cls as first parameter which refers to the class itself
# and can access class variables and other class methods.
# Normal method takes self as first parameter which refers to the instance of the class and can access instance variables and other instance methods.
# Static method does not take self or cls as first parameter and cannot access instance or class variables directly.
# It is used for utility functions that are related to the class but do not need access to instance or class data.
print('-------------------------------')
# Example of class method and normal method
class Circle:
    pi = 3.14159

    def __init__(self, radius):
        self.radius = radius

    def area(self): # Normal method
        return Circle.pi * (self.radius ** 2)

    @classmethod
    def from_diameter(cls, diameter): # Class method
        radius = diameter / 2
        return cls(radius) # Create instance using class method

# Example usage
circle1 = Circle(5)
print(f'Area of circle with radius {circle1.radius}, {circle1.from_diameter(12)}: {circle1.area()}')
circle2 = Circle.from_diameter(12)
print(f'Area of circle with radius {circle2.radius}: {circle2.area()}')
#How can I update the radius in area method ?

# shows how class methods can be used as alternative constructors. Normal method area calculates the area of the
# circle using the instance's radius. Thus when next time you need to decide between using a class method or a normal
# method, consider whether you need to operate on the class itself (use class method) or on individual instances (use normal method).

