print('zip function with equal length iterables')
#-----------------------------------------------
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
zipped = zip(list1, list2) # creates an list of tuples mapping elements from both lists
print(list(zipped))
print('-'*40)
#-----------------------------------------------
print('zip function with unequal length iterables')
#-----------------------------------------------
list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c']
zipped = zip(list1, list2) # stops at the shortest iterable
print(list(zipped))
print('-'*40)
#-----------------------------------------------
print('unzip using zip function')
#-----------------------------------------------
zipped = [(1, 'a'), (2, 'b'), (3, 'c')]
list1, list2 = zip(*zipped) # unpacking the list of tuples
print('List 1:', list(list1))
print('List 2:', list(list2))
print('-'*40)
#-----------------------------------------------
print('Using zip to create a dictionary')
#-----------------------------------------------
keys = ['name', 'age', 'city']
values = ['Alice', 30, 'New York']
my_dict = dict(zip(keys, values))
print(my_dict)
print('-'*40)
#-----------------------------------------------
print('cosine similarity')
#-----------------------------------------------
import math
def cosine_similarity(vec1, vec2):
    dot_product = sum(a*b for a, b in zip(vec1, vec2))
    magnitude1 = math.sqrt(sum(a**2 for a in vec1))
    magnitude2 = math.sqrt(sum(b**2 for b in vec2))
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    return dot_product / (magnitude1 * magnitude2)
vector1 = [1, 2, 3]
vector2 = [4, 5, 6]
similarity = cosine_similarity(vector1, vector2)
print(f'Cosine Similarity: {similarity}')
print('-'*40)
#-----------------------------------------------
print('dot product using zip')
#-----------------------------------------------
def dot_product(vec1, vec2):
    return sum(a*b for a, b in zip(vec1, vec2))
vector1 = [1, 2, 3]
vector2 = [100, 5, 6]
product = dot_product(vector1, vector2)
print(f'Dot Product: {product}')
print('-'*40)
#-----------------------------------------------
print('magnitude of vectors')
#-----------------------------------------------
def magnitude(vec):
    return math.sqrt(sum(a**2 for a in vector1))
vector1 = [1, 2, 3]
vector2 = [100, 20, 50]
v1 = magnitude(vector1) # formula: sqrt(x1^2 + x2^2 + ... + xn^2)
v2 = magnitude(vector2)
print(f'Magnitude of vector1: {v1}')
print(f'Magnitude of vector2: {v2}')
print('-'*40)
#-----------------------------------------------
print('cosine similarity')
def cosine_similarity(vector1, vector2):
    if v1 == 0 or v2 == 0:
        return 0.0
    return product / (v1 * v2)
similarity = cosine_similarity(vector1, vector2)
print(f'Cosine Similarity: {similarity}')
print('-'*40)
#-----------------------------------------------
print('cosine similaity limited to 2D vectors'
      'its limit is 1 to -1'
      '1 means both vectors are in same direction'
      '-1 means both vectors are in opposite direction'
      '0 means both vectors are orthogonal to each other')
#-----------------------------------------------
vector1 = [1, 0]
vector2 = [0, 1]
similarity = cosine_similarity(vector1, vector2)
print(f'Cosine Similarity (Orthogonal Vectors): {similarity}')