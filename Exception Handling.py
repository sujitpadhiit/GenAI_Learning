print('try, except in error handling')

try:
    x = 10/0 #This line will cause error
    print(x)
except ZeroDivisionError:
    print("Error : Cannot divide by zero !")
print('--------------------')
try:
    x = 10/0
    print(x)
except Exception: #if error is not known use Exception
    print("Error : Cannot divide by zero !")

print('--------------------')
try:
    x = 10/0
    print(x)
except Exception as e: #if error is not known use Exception
    print("Error : Cannot divide by zero !")
    # raise e # Raise an exception - Print the traceback of error line and what is the error
# without raiseing an exception python will run the codes after the error code line but with raise it will stop executing the error after the exception line
print('--------------------------------------------')
print('Multiple Error Handling')

# try:
#     # value = int(input("Enter a number: "))
# except ValueError:
#     print("Error : Conversion to integer failed")
#     int(input("Enter a number: "))
# else:
#     print('Entered wrong type, please enter a number')

print('--------------------------------------------')

try:
    file = open('test.txt', "r")
    file.write("Hello")
except Exception as e:
    print("Error Writing file", e)
    raise e
# finally: #will execute whether raise exception or not.
    file.close()
    print('File Closed')

print('--------------------------------------------')

import math

def calculate_square_root(x):
    if x < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return math.sqrt(x)

# Example usage
try:
    result = calculate_square_root(-4)
    print(f"Square root: {result}")
except ValueError as ve:
    print(f"Error: {ve}")
print('--------------------------------------------')
print('Custom Exception')
class CustomError(Exception):
    def __init__(self, message, error_code=None):
        super().__init__(message)
        self.error_code = error_code

    def __str__(self):
        if self.error_code:
            return f"{super().__str__()} (Error Code: {self.error_code})"
        return super().__str__()

# Example usage
def validate_age(age):
    if age < 0 or age > 100:
        raise CustomError("Age must be between 0 and 100", error_code=1001)
    return f"Valid age: {age}"

# Testing the custom exception
try:
    result = validate_age(150)
    print(result)
except CustomError as ce:
    print(f"Caught CustomError: {ce}")