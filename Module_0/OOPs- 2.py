print('Class Inharitance Example')
class Employee:
    def __init__(self, name, emp_id, role):
        self.name = name
        self.emp_id = emp_id
        self.role = role

    def show_details(self):
        print(f'Name: {self.name}, ID: {self.emp_id}, Role: {self.role}')

class Manager(Employee): # Inheritance - Have all properties of Employee class including attributes and methods
    def __init__(self,name, emp_id, role):
        super().__init__(name, emp_id, role) # Call the constructor of the parent class

    def assign_task(self, task, employee):
        print(f'Manager {self.name} assigned task "{task}" to employee {employee.programming_language}.')

class Developer(Employee):
    def __init__(self, name, emp_id, role, programming_language):
        super().__init__(name, emp_id, role)
        self.programming_language = programming_language

    def develop_feature(self, feature):
        print(f'Developer {self.name} is developing feature: {feature} using {self.programming_language}.')
# Example usage
manager1 = Manager('Alice', 'M001', 'Project Manager')
developer1 = Developer('Bob', 'D001', 'Software Developer', 'Python')
manager1.show_details()
developer1.show_details()
manager1.assign_task('Implement Login Feature', developer1)
developer1.develop_feature('Login Feature')

from abc import ABC, abstractmethod
class A:
    def __init__(self, a):
        self.a = a
    def method_a(self):
        print(f"Method A from Class A have value {self.a}")
class B:
    def __init__(self, b):
        self.b = b
    def method_b(self):
        print(f"Method B from Class B have value {self.b}")
class C(ABC):
    @abstractmethod
    def method_c(self):
        pass
class D(A, B, C): # A is immediate parent class, B is super parent class, C is abstract parent class
    def __init__(self, a, b,  d):
        A.__init__(self, a) # Initialize A part
        B.__init__(self, b) # Initialize B part
        self.d = d
    def method_c(self): # Implementing abstract method
        print("Method C implemented in Class D")
    def method_d(self):
        print(f"Method D from Class D {self.d}")

# Example usage
d_instance = D(10, 30, 40   )
d_instance.method_a()  # From Class A
d_instance.method_b()  # From Class B
d_instance.method_c()  # Implemented in Class D
d_instance.method_d()  # From Class D
