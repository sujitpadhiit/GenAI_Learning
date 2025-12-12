print('String methods bydefault in python')
print(str.lower('ABC'))
print(str.upper('ABC'))
print(str.capitalize('ABC'))
print(str.title('ABC'))
print(str.__len__('ABC'))
print('-'*50)
#--------------------------------------------------
text = "I love Python programming. Python is a coding language"
print(text)
print(text.find('Python')) #First occurrence index
print(text.rfind('Python')) #last occurrence index
print(text.count('Python')) #Number of times python appears
print(text.startswith('P')) #True/False
print(text.endswith("e"))

text.strip()
text.lstrip()
text.rstrip()
#--------------------------------------------------
#Replace
text1= text.replace('Python','Java')
print(text1)
#Split & Join
l = 'apple, banana, mango'
fruit = l.split(",")

print(fruit)
j = "\n".join(fruit)
print(j)
#Membership operator - in
#--------------------------------------------------
print('-'*50)
print('Methods for list')
num = [1,2,3]
num.append(4) #add element at end
print(num)

num1 = [0]+num #add element at first
print(num1)
#--------------------------------------------------
#Extend
num.extend([5,6,7])
print(num)

#Insert at particular index
num.insert(1,8)
print(num)

#remove
print('pop')
num.pop() #Remove last element
print(num)
num.pop(1) #Removes the 1st index value
print(num)
num.remove(1) #Remove the element
print(num)
# num.clear() #Clear all element
print(num)
#--------------------------------------------------
print('-'*50)
print('Reversing & Sorting')

num.sort(reverse=True)
print(num)
num.sort()
print(num)
print('-'*50)
#--------------------------------------------------
print('List Slicing')
print(num[0:2]) #Excluding 2nd index
print(num[::-1]) #reverse the list
print(num[:len(num):2])#with step 2 starts from 0 index
print(len(num))
#--------------------------------------------------
print('-'*50)
print(4 in num)
#--------------------------------------------------
print('-'*50)
student = {"name": "Sujit", "age": 40, "course": {"Course1":"Python", "Course2": ""}}

student.update({"age": 35})
print(student)
print(student.get("name"))
print(student.get("Unknown"))
print(student.keys())
print(student.values())
print(student.items())
print(student.setdefault("course")) #will not do anything as the key exist
print(student.setdefault("course", {}))
print(student.setdefault("email", "unknown@org.com"))
print(student)

#--------------------------------------------------
print('-'*50)
student.pop("email") #remove the element
print(student)
# student.pop("x") #Throws error
p= student.popitem() #Removes the last key, value pair and return as tuple
print(p)
print(student)

#--------------------------------------------------
print('-'*50)
print('From Keys')

keys = ["id", "name", "age"]
new_dict = dict.fromkeys(keys) #assign values as none
print(new_dict)

