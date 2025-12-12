#Data Class - to store data as a unit
#do not do runtime type error
#wrong type also it pass
from dataclasses import dataclass
from datetime import date
@dataclass #annotation is required
class Employee: # __init__ method not required python automatically generates - __init__, __repr__
    name: str
    emp_id: int
    department: str
    joining_date: date
    salary: int

#create_object
e1 = Employee("Sujit", "abc123", "IT", date(2024,1,1),50000)
e2 = Employee("Rahul", "125", "IT", date(2024,2,1),80000)
e3 = Employee("Sujit", "123", "IT", date(2024,1,1),50000)

print(e1)
print(e1 == e3)

#Post init method
#In Python, __post_init__ is commonly used with dataclasses
# to run custom logic right after the generated __init__ finishes.
from dataclasses import dataclass, field

@dataclass
class User:
    first_name: str
    last_name: str
    # Computed field, not passed in __init__
    full_name: str = field(init=False)

    def __post_init__(self):
        # Runs automatically after __init__
        self.full_name = f"{self.first_name} {self.last_name}"

u = User(first_name="Virat", last_name="Kohli")
print(u)
print(u.full_name)  # Virat Kohli

#__post_init__ is required when you need to perform actions after all the attributes
# have been initialized, such as setting computed fields, running validations,
# or initializing attributes that depend on others. The standard __init__ in a dataclass
# is automatically generated and only sets the provided values; __post_init__ allows
# you to add custom logic that uses those values right after initialization.

# For example, if you want to:
# Compute a derived attribute based on other attributes.
# Validate or transform input values.
# Initialize attributes that cannot be set directly during __init__.
# Without __post_init__, you would have to manually override __init__,
# which can be error-prone and less readable.

print('-'*50)
#Pydantic
from pydantic import BaseModel, Field, EmailStr


class User(BaseModel):
    name: str = Field(min_length=3, max_length=20)
    age: int = Field(ge=18, le=100)
    email: str = EmailStr

# This will raise an error if types are incorrect
user = User(name="123", age="19", email="virat@example.com")
print(user)