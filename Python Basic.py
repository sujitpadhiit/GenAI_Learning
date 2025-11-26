age = 25
height = 6.78

print(type(age))
print(age.__sizeof__())

print(type(height))
print(height.__sizeof__())

abool = True    #store as an integer 1 or 0 thats an interger but typ is boolean

print(type(abool))
print(abool.__sizeof__())

str = "Hello world"
print(type(str))
print(str.__sizeof__())

# Indexing in string

print(str[0])
print(str[-1])
print(len(str))
# print(str[12])

#List
l = [1, 2, 3,'a']
print("List ", l)
print("Type: ", type(l))
print("Memory size: ",l.__sizeof__())

l[0] = 99   #List are mutable
print("List ", l)

#Tuple
t1 = (1,2,3,'a')
print("Tuple ", t1)
print('Type:',type(t1))
print("Memory Size: ",t1.__sizeof__())

# Tuples are immutable
# t1[0] = 99
# print("Tuple ", t1)

# Type casting
s = '123'
print(int(s))    # 123
print(float(s))    # 123.0
# print(str(s))      # '123'

print(int(True))   # 1
print(int(False))  # 0

print(float(True))   # 1.0
print(float(False))  # 0.0



