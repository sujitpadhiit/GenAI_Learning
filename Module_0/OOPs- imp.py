# class book:
#     pass
# b = book()
# print(b) #prints the memory location of the object
# b.title = "Python Programming" # Dynamically adding attributes to the object
# b.author = "John Doe"
# b.price = 29.99
# print(f'Title: {b.title}, Author: {b.author}, Price: {b.price}')

# __str__ method
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def __str__(self): #dunder method
        return f'Book Title: {self.title}, Author: {self.author}, Price: ${self.price}'
# Example usage
book1 = Book("Python Programming", "John Doe", 29.99)
print(book1) # This will call the __str__ method and print a readable representation of the object
print(book1.__str__())


# You can not call __str__ method directly like book1.__str__() but it is called automatically when you use print(book1)
# without __str__ method it would print something like <__main__.Book object at 0x7f9c8c8c8c10>
print('---------------------')
#convert int to string using __str__ method
num = 100
print(str(num)) # This will call the __str__ method of int class and convert int to string
print(num.__str__()) # This will also call the __str__ method of int class and convert int to string
# Similarly, other built-in types like float, list, dict also have __str__ method to convert them to string representation
flt = 10.5
print(str(flt))
print(flt.__str__())
lst = [1, 2, 3, 4, 5]
print(str(lst))
print(lst.__str__())
dct = {'a': 1, 'b': 2, 'c': 3}
print(str(dct))
print(dct.__str__())

print('---------------------')

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def __str__(self): #dunder method
        return f'Book Title: {self.title}, Author: {self.author}, Price: ${self.price}'
#operator overriding in python
    def __eq__(self, other): #overriding the address
        return self.title == other.title and self.author == other.author and self.price == other.price

    def __add__(self, other):
        return Book(self.title + other.title, self.author + other.author, self.price + other.price)
print('double equal to operator')
book1 = Book("Python Programming", "John Doe", 29.99)
book2 = Book("Java Programming", "xyz", 40)
print(book1 == book2) # it refers to the address of both object not the content

print('------------------------')
print(book1.__eq__(book2))
print(1+2)
print(book1.price+book2.price)
print(book1.__add__(book2))



