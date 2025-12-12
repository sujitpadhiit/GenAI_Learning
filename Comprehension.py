print('List Comprehensions')
#-----------------------------------------------
square = [x*x for x in range(1,10)]
print(square)
print('-'*10)
even_num = [x for x in range(1,51) if x%2==0]
print(even_num)
print('-'*10)
labels  = ['even' if n%2 == 0 else 'odd' for n in range(1,21)]
print(labels)
print('-'*40)
#-----------------------------------------------
print('list comprehension with nested loops')
pairs = [(x, y) for x in range(1,4) for y in ['a','b','c']]
print(pairs)
print('-'*40)
#-----------------------------------------------
print('Dictionary Comprehensions')
#-----------------------------------------------
square_dict = {x: x*x for x in range(1,6)}
print(square_dict)
print('-'*40)
#-----------------------------------------------
print('tuple to dictionary comprehension')
#-----------------------------------------------
tuples = [('a', 1), ('b', 2), ('c', 3)]
dict_from_tuples = {key: value for key, value in tuples}
print(dict_from_tuples)
print('-'*40)
#-----------------------------------------------
cleaning_data = {'a': 1, 'b': 'Rahul', 'c': 3, 'd': 'None', 'e': 5.5, 'f': None}
# keep entries with numeric values
cleaned_dict = {k:v for k,v in cleaning_data.items() if v is not None and isinstance(v, (int, float))}
print(cleaned_dict)
print('-'*40)
#-----------------------------------------------
print('lambda functions')
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
num = lambda x:x*2
print(num)
doubled = list(map(num, numbers)) # map applies the lambda function to each element
print(doubled)
print('-'*40)
#-----------------------------------------------
print('Lambda with map() function')
#-----------------------------------------------
numbers = [1, 2, 3, 4, 5]
square_num = list(map(lambda x : x**2 , numbers))
print(square_num)
print('-'*40)
#-----------------------------------------------
print('Lambda with filter() function')
#-----------------------------------------------
even_numbers = list(filter(lambda x: x%2==0, numbers)) # filter function takes lamba function with condition and iterable
print(even_numbers)
print('-'*40)
#-----------------------------------------------
print('Lambda with reduce() function')
#-----------------------------------------------
from functools import reduce
product = reduce(lambda x, y: x*y, numbers) # reduce takes lambda function with two arguments and iterable
print(product)
print('-'*40)
#-----------------------------------------------
print('Sorting with lambda')
#-----------------------------------------------
points = [(1, 2), (4, 1), (5, -1), (2, 3)]
# sort by x-coordinate
points_sorted_x = sorted(points, key=lambda point: point[0])
print('Sorted by x-coordinate:', points_sorted_x)
# sort by y-coordinate
points_sorted_y = sorted(points, key=lambda point: point[1])
print('Sorted by y-coordinate:', points_sorted_y)
print('-'*40)
#-----------------------------------------------
print('longest word using lambda and reduce')
#-----------------------------------------------
words = ['apple', 'banana', 'cherry', 'date']
longest_word = reduce(lambda x,y : x if len(x) > len(y) else y, words) # lam
print(longest_word)
print('-'*40)
#-----------------------------------------------
print('End of Comprehension and Lambda examples')
#-----------------------------------------------
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squared = [x**2 for x in numbers]
print("Squared Numbers:", squared)
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even_numbers)
print