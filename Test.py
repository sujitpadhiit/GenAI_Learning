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