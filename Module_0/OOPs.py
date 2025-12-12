#attributes and methods in OOPs
# variable if defined inside a class is called attribute
# function defined inside a class is called method
class person:
    # attribute
    name = "Sujit"
    age = 30
    city = 'Bengaluru'

    # method
    def greet(self):
        return f"Hello, my name is {self.name}."
    def age_info(self):
        return f"I am {self.age} years old."
    def location(self):
        return f"I live in {self.city}."
# create an object of the class
p1 = person() # what happens here? - memory is allocated for the object p1 - instance of class person
print(person()) #prints the object memory address
print("Name:", p1.name) #access attribute using object
print("Age:", p1.age)
print("City:", p1.city)
print(p1.greet()) # call method using object
print(p1.age_info())
print(p1.location())

# create another object of the class
p2 = person()
print(person())
p2.name = "Alice"  # modify attribute for p2
p2.age = 28
p2.city = "New York"
print("Name:", p2.name) #access attribute using object
print("Age:", p2.age)
print("City:", p2.city)
print(p2.greet()) # call method using object
print(p2.age_info())
print(p2.location())
print('-'*40)
#----------------------------------------------
print('example of higher order functions')
#-----------------------------------------------
def house(name,age,city,country,profession): #parameters of higher order function
    def address(): #Function with no parameters
        return f'{name} lives in {city}, {country}.'
    def cooking(recipe): #function with one parameter - parameter must be provided when calling this inner function
        return f'{name} is cooking {recipe}.'
    def sleep(hours):
        return f'{name} sleeps for {hours} hours daily.'
    def details():
        return f'{name} is a {age} years old {profession}.'
    return address, cooking, sleep, details
address_func, cooking_func, sleep_func, details_func = house('Sujit', 30, 'Bengaluru', 'India', 'Engineer')
#Tuple unpacking of returned functions from higher order function

#Until higher order function return is called, inner functions are not created
# Until here, only house function is created in memory
# Now, when we call the inner functions, they get created in memory
print(address_func())
print(cooking_func('Pasta'))
print(sleep_func(7))
print(details_func())
#Until the inner function is in the return statement of the higher order function, it is not created in memory
# Thus, higher order functions help in reducing memory consumption by creating inner functions only when needed

#define class - class is a blueprint for creating objects
#Class is a user-defined data type
#Class is a way to bundle data and functionality together
#logic of OOPs - Object Oriented Programming
# four pillars of OOPs - Encapsulation, Abstraction, Inheritance, Polymorphism
#Encapsulation - wrapping data and methods into a single unit - class
#Abstraction - hiding complex implementation details and showing only the necessary parts
#Inheritance - mechanism of acquiring properties and behaviors from a parent class to a child class
#Polymorphism - ability to take many forms - same method name can be used in different classes

#Define __init_ method - constructor - special method that is called when an object is created
class house: #define class named house - similar to defining a higher order function
    def __init__(self, owner, location, size, price): #__init__ method with parameters
        print(owner)
        print(location)
        print(size)
        print(price)

# create object of the class
h1 = house('Sujit', 'Bengaluru', '2000 sqft', 5000000) # it is a constructor call - automatically called when object is created
h2 = house('Alice', 'New York', '1500 sqft', 8000000) # no of arguments must match the parameters in __init__ method
print(h1)

# What is __init__?
# Think of a class as a factory that makes cars.
# The __init__ method is like the setup process in the factory.
# When you ask the factory to make a new car, it runs the setup process to decide what color, model, and features the car should have.
# In Python, when you create an object (like Car()), Python runs the __init__ method to set up that object’s initial data.

# What is self?
# self is like the factory worker who is building that specific car.
# The worker knows which car they are working on and can attach parts (data) to it.
# In code, self lets you store and access the data for each individual object.

#__init__ and self together:
#When you create a new object of a class, Python automatically calls the __init__ method and passes the new object as the first argument (self).
#This way, __init__ can set up the object with the data you provide when you create it.

#basically , __init__ initializes the object with specific data when it is created, and self refers to that specific object being created.
#without __init__ (constructor)
#self allows you to set and get data for each object separately.
#self is always the first parameter of any method in a class, including __init__.
#self is not a keyword, you can use any name, but using self is a strong convention in Python.
#self creates a memory space for each object to store its own data. without self, all objects would share the same data as no unique memory space would be allocated.

#why class is needed?
#Classes help in organizing code, reusing code, and modeling real-world entities.
#Classes provide a way to bundle data and functionality together.
#Classes promote code reusability through inheritance.
#Classes help in managing complexity by providing abstraction and encapsulation.
#Classes enable polymorphism, allowing the same interface to be used for different underlying forms (data types).
#Classes are fundamental to Object-Oriented Programming (OOP) and help in creating modular and maintainable code.
#Classes are used in many real-world applications, such as web development, game development, data analysis, postal systems, banking systems, etc.
# why use OOPs?

#class level vs instance level
#class level - attributes and methods that are shared by all instances of the class.
# These class level attributes and methods are defined directly within the class and are not tied to any specific instance.
#instance level - attributes and methods that are specific to each instance of the class.
# These instance level attributes and methods are defined within the __init__ method or other instance methods and are tied to a specific instance of the class.
class Car:
    # class level attribute
    wheels = 4

    def __init__(self, make, model, year):
        # instance level attributes
        self.make = make
        self.model = model
        self.year = year

    # instance level method
    def display_info(self):
        return f'{self.year} {self.make} {self.model} with {Car.wheels} wheels.'
# create instances of the class
car1 = Car('Toyota', 'Camry', 2020)
car2 = Car('Honda', 'Civic', 2019)
print(car1.display_info())
print(car2.display_info())

class BankAccount:
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount: float):
        if amount > 0:
            self.balance += amount
            print(f'Deposited {amount}. New balance is {self.balance}.')
        else:
            print('Deposit amount must be positive.')

    def withdraw(self, amount: float):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f'Withdrew {amount}. New balance is {self.balance}.')
        else:
            print('Insufficient balance or invalid withdrawal amount.')
    def check_balance(self):
        return self.balance
# Example usage
account1 = BankAccount('123456789', 'John Doe', 500.0)
account1.deposit(150.0)
account1.withdraw(700.0)
print("Current Balance:", account1.check_balance())
print('-'*40)
#----------------------------------------------
print('example of Public vs Private members in OOPs')
#-----------------------------------------------
#Public members - accessible from anywhere - inside and outside the class
#Private members - accessible only within the class - not accessible from outside the class
class Employee:
    def __init__(self, name, salary):
        self.name = name          # public attribute
        self.__salary = salary    # private attribute

    def display_info(self):
        return f'Employee Name: {self.name}, Salary: {self.__salary}'

    def get_salary(self):          # getter method for private attribute
        return self.__salary
    def set_salary(self, new_salary): # setter method for private attribute. You can add validation here if needed
        #Validation - Provide password/OTP to access salary can be implemented here
        self.__salary = new_salary

    def __private_method(self):    # private method
        return "This is a private method."
# create an object of the class
emp = Employee('Alice', 70000)
print(emp.display_info())          # accessing public method
print("Salary via getter:", emp.get_salary())  # accessing private attribute via public method
print(emp.name)
emp.set_salary(80000)              # setter method to modify private attribute
print("Updated Salary via getter:", emp.get_salary())
# print(emp.__salary)              # trying to access private attribute directly - will raise AttributeError
# print(emp.__private_method())    # trying to access private method directly - will raise Attribute
#Access private method using name mangling
print(emp._Employee__private_method()) # accessing private method using name mangling
#Name mangling - Python internally changes the name of private members to include the class name
#This makes it harder (but not impossible) to access private members from outside the class
#Name mangling is done by prefixing the class name to the private member name with a single underscore
#For example, a private attribute __salary in class Employee becomes _Employee__salary
print('-'*40)
#---------------------------------------------
print('Polimorphism in OOPs - example of Abstraction and Inheritance')
#-----------------------------------------------
#Abstraction - hiding abstract methods and showing only the necessary parts
#Abstract class - class that contains one or more abstract methods
#Abstract method - method that is declared but contains no implementation - Placeholder for future implementation
class xyz(): #Parent of xyz is object class - No class is without a parent class in Python
    #What is object class? - It is the base class for all classes in Python
    #What is inside object class? - It contains default methods like __init__, __str__, __repr__, etc.
    pass

from abc import ABC, abstractmethod
class Mobile(ABC):  # Parent class - ABC and Abstract/Child class - Mobile - Mobile is an abstract class
    mobile_name = "Generic Mobile"
    mobile_type = "Smartphone"
    @abstractmethod # Annotation to indicate abstract method - compulsory to annotate abstract methods
    def speaker(self):
        pass  # Abstract method
    @abstractmethod
    def camera(self):
        pass  # Abstract method
    @abstractmethod
    def screen_type(self):
        pass
#Polimorphism - ability to take many forms
#Compile time polymorphism - method overloading - same method name with different parameters - Not supported in Python
#Runtime polymorphism - method overriding - same method name in parent and child class with different implementation

#Inheritance - mechanism of acquiring properties and behaviors from a parent class to a child class
#Parent class - base class, super class
#Child class - derived class, sub class
#Single Inheritance - when a child class inherits from a single parent class
#Multiple Inheritance - when a child class inherits from multiple parent classes
#Multilevel Inheritance - when a child class inherits from a parent class, which in turn inherits from another parent class
#Hierarchical Inheritance - when multiple child classes inherit from a single parent class
#Hybrid Inheritance - combination of two or more types of inheritance
class Motorola(Mobile):  # Derived class
    mobile_name = "Motorola" # Overriding class level attribute from parent class
    camera_resolution = "48MP"
    speaker_type = "Mono"
class Samsung(Mobile):  # Another derived class
    mobile_name = "Samsung"

class MotorolaEdge(Motorola):  # Another derived class
    mobile_name = "Motorola Edge"
    camera_resolution = "64MP"
    speaker_type = "Stereo"
    def screen_type(self):
        pass

    def speaker(self):
        return f"Motorola Edge  of brand {self.mobile_name} speaker with {self.speaker_type} type is a {self.mobile_type}." #runtime polymorphism - method overriding
    def camera(self):
        return f"Motorola Edge of brand {self.mobile_name} camera with {self.camera_resolution} resolution."

#Instance of derived class
motorola_edge = MotorolaEdge()
print(motorola_edge.speaker())
print(motorola_edge.camera())
print(motorola_edge.screen_type())



print('-'*40)
#----------------------------------------------
print('Encapsulation in OOPs')
#-----------------------------------------------
#Encapsulation - wrapping data and methods into a single unit - class
#Encapsulation helps in data hiding and restricting direct access to class members
class BankAccount:
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        self.__account_number = account_number  # private attribute
        self.__account_holder = account_holder  # private attribute
        self.__balance = balance                # private attribute

    def deposit(self, amount: float):
        if amount > 0:
            self.__balance += amount
            print(f'Deposited {amount}. New balance is {self.__balance}.')
        else:
            print('Deposit amount must be positive.')

    def withdraw(self, amount: float):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f'Withdrew {amount}. New balance is {self.__balance}.')
        else:
            print('Insufficient balance or invalid withdrawal amount.')

    def check_balance(self):
        return self.__balance
# Example usage
account1 = BankAccount('123456789', 'John Doe', 500.0)
account1.deposit(150.0)
account1.withdraw(700.0)
print("Current Balance:", account1.check_balance())


#----------------------------------------------
print('example of Inheritance in OOPs')
#-----------------------------------------------

#Example of Single Inheritance
