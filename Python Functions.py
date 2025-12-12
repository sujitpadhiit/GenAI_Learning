#-----------------------------------------------
#Functions
#-----------------------------------------------


def multiply(a, b=3)-> int:    # always pass the default parameter at the end
    """Returns the product of a and b.
    Args / Parameters:
        a (int): The first number
        b (int): The second number.
    Returns product of 2 numbers """
    return a * b
y = multiply(10)  #multiply(a: int, b: int): int here is just a hint to the user python does not enforce it as it has no compiler
print(y)
print('-'*40)
z = multiply('Hello ',5) #String can also be multiplied with an integer
print(z)
print('-'*40)
#-----------------------------------------------
#String Interpolation / f-strings
#-----------------------------------------------
User_Bal = 5000
withdrawl = 1500

print(f'withdrawing {withdrawl} \nfrom your account balance of {User_Bal} \nand the remaining balance is {User_Bal - withdrawl}')
print('-'*40)
#-----------------------------------------------
#Function returning multiple values
#-----------------------------------------------

def arithmetic_operations(x: int, y: int):
    """Returns the sum, difference, product and quotient of x and y.
    Args / Parameters:
        x (int): The first number
        y (int): The second number.
    Returns sum, difference, product and quotient of 2 numbers """
    sum = x + y
    difference = x - y
    product = x * y
    quotient = x / y
    return sum, difference, product, quotient # returning multiple values as a tuple
a, b, c, d = arithmetic_operations(10, 3) # unpacking the returned tuple into multiple variables
            # tuple unpacking no of variables should match the number of returned values
print(f'Sum: {a}, Difference: {b}, Product: {c}, Quotient: {d}')

print('-'*40)
#-----------------------------------------------
#Positional Arguments vs Keyword Arguments
#-----------------------------------------------
def add_numbers(*args): #ultiple positional arguments
    """Returns the sum of all numbers passed as arguments.
    Args / Parameters:
        *args: Variable length argument list.
    Returns sum of all numbers """
    # total = 0
    # for num in args:
    #     total += num
    # return total
    return sum(args)
result = add_numbers(10, 20, 30, 40, 50)  # Positional arguments - all arguments are passed as tuple
print(f'Sum using positional arguments: {result}')
print('-'*40)

#ultiple keyword arguments
def display_info(**kwargs):
    """Displays the key-value pairs passed as keyword arguments.
    Args / Parameters:
        **kwargs: Variable length keyword argument list.
    """
    for key, value in kwargs.items():
        print(f'{key}: {value}')
    print(kwargs)
display_info(name='Alice', age=30, city='New York')  # Keyword arguments - all arguments are passed as dictionary
print('-'*40)

#-----------------------------------------------
#Combination of Positional and Keyword Arguments
#-----------------------------------------------
def mixed_arguments(a, b=2, *args, c, d=100, **kwargs): # combination of all types of arguments
    """Demonstrates the use of positional, default, variable length and keyword arguments.
    Args / Parameters:
        a: Positional argument.
        b: Default argument.
        *args: Variable length argument list.
        **kwargs: Variable length keyword argument list.
    """
    print(f'Positional argument a: {a}')
    print(f'Default argument b: {b}')
    print(f'Variable length arguments args: {args}')
    print(f'Default keyword argument c: {c}')
    print(f'Default keyword argument d: {d}')
    print(f'Keyword arguments kwargs: {kwargs}')
mixed_arguments(10,20, 30, 40, c=300,d=200, name='Bob', age=25) #do i have to pass b here? yes, positional arguments must be passed in order
print('-'*40)
#-----------------------------------------------
#Global Keyword - Not a good practice to use global variables
#-----------------------------------------------
counter = 0  # Global variable
def increment_counter():
    """Increments the global counter variable by 1."""
    global y  # Declare counter as global to modify it
    y=20
    x = 2
    x += 1
    print(f'Counter inside function: counter:{counter}, x: {x}')
increment_counter()
y=30
print(f'global y : {y}')

print('-'*40)
#-----------------------------------------------
#Lambda Functions
#-----------------------------------------------
# Regular function
def square(x):
    """Returns the square of x."""
    return x * x
print(f'Square using regular function: {square(5)}')
# Lambda function
square_lambda = lambda x: x*x
print(f'Square using lambda function: {square_lambda(5)}')
print('-'*40)
# Lambda function with multiple arguments
add = lambda x,y: x+y
print(f'Addition using lambda function: {add(10, 20)}')
print('-'*40)
Even_Num = lambda x: x%2 == 0
print(f'Number is even: Even_Num(5): {Even_Num(5)}')
print('-'*40)
L_sum = lambda *args: sum(args)
print(f'Sum using lambda with variable arguments: {L_sum(1,2,3,4,5)}')
print('-'*40)
#-----------------------------------------------
#IF Condition in Lambda
#-----------------------------------------------
Weather = lambda a, b: 'Hot' if a > b else 'Cool'
Temp = Weather(30, 25)
print(f'Weather is {Temp}')

print('-'*40)
#-----------------------------------------------
#Match Case Statement (Python 3.10+)
#-----------------------------------------------
def day_of_week(day_num):
    """Returns the name of the day corresponding to the given day number.
    Args / Parameters:
        day_num (int): The day number (1-7).
    Returns name of the day """
    match day_num:
        case 1:
            return 'Monday'
        case 2:
            return 'Tuesday'
        case 3:
            return 'Wednesday'
        case 4:
            return 'Thursday'
        case 5:
            return 'Friday'
        case 6:
            return 'Saturday'
        case 7:
            return 'Sunday'
        case _:
            return 'Invalid day number'

day = 6 #int(input('Please provide the day number (1-7): '))
day_name = day_of_week(day)
print(f'Day {day} is {day_name}')

print('-'*40)
#-----------------------------------------------
print('for loop and range()')
#range(start, stop, step) - start is inclusive, stop is exclusive
#-----------------------------------------------
for i in range(1, 6):
    print(i)
print('-'*40)
for i in range(5):   # starts from 0 till 4
    print(i)
print('Range with step')
for i in range(1, 11, 2):  # step of 2
    print(i)
print('Range with negative step')
for i in range(10, 0, -1):  # decrementing
    print(i)
print('-'*40)
#-----------------------------------------------
print('while loop')
#-----------------------------------------------
count = 1
while count <= 5:
    print(count)
    count += 1
print('-'*40)
#-----------------------------------------------
print('break')
#-----------------------------------------------
for i in range(1, 11):
    if i == 6:
        break   # exit the loop
    print(i)
print('-'*40)
print('Continue - skip the even numbers')
for i in range(1, 11):
    if i % 2 == 0:
        continue   # skip the even numbers - it will skip the current iteration and move to next
    print(i)
print('-'*40)
#-----------------------------------------------
print('Nested Loops')
#-----------------------------------------------
for i in range(1, 4):
    for j in range(4, 8):
        print(f'i: {i}, j: {j}')
        # print('iteration of inner loop')
    print('iteration of outer loop')
#-----------------------------------------------
print('Enumerate Function') # provides index and value
#-----------------------------------------------
fruits = ['apple', 'banana', 'cherry']
for fruit in enumerate(fruits):  # returns index and value as tuple
    print(fruit)
for index, fruit in enumerate(fruits): # unpacking the tuple
    print(index,fruit)
print('-'*40)
#-----------------------------------------------
print('Zip Function') # combines multiple iterables
#-----------------------------------------------
names = ['Alice', 'Bob', 'Charlie'] #both lists should be of same length
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f'{name} is {age} years old')
print('-'*40)
#-----------------------------------------------
print('iteration over Dictionary')
#-----------------------------------------------
person = {'name': 'Alice', 'age': 30, 'city': 'New York'}
for key in person: # by default iterates over keys
    print(f'Key: {key}, Value: {person[key]}')
print('-'*40)
print('items() method')
print(list(person.items())) # returns list of key-value pairs as tuples
print('-'*40)
for key, value in person.items(): # iterates over key-value pairs
    print(f'Key: {key}, Value: {value}')
print('-'*40)
#-----------------------------------------------
print('iteration over Set')
#-----------------------------------------------
unique_numbers = {1, 2, 3, 4, 5}
for num in unique_numbers:
    print(num)
print('-'*40)
#-----------------------------------------------
print('List Comprehensions')
#-----------------------------------------------
square = [x*x for x in range(1,10)]
print(square)
print('-'*40)
even_num = [x for x in range(1,51) if x%2==0]
print(even_num)
print('-'*40)
#-----------------------------------------------
print('Dictionary Comprehensions')
#-----------------------------------------------
square_dict = {x: x*x for x in range(1,6)}
print(square_dict)
print('-'*40)
#-----------------------------------------------
print('Lambda with map() function')
#-----------------------------------------------
numbers = [1, 2, 3, 4, 5]
square_num = list(map(lambda x: x**2, numbers))
print(square_num)