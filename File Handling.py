print('writing to file')
#-----------------------------------------------
file_path = 'sample_output.txt'
with open(file_path, 'w') as file:
    file.write('Hello, this is a sample output file.\n')
    file.write('Writing data to files in Python is easy!\n')
    for i in range(1, 6):
        file.write(f'This is line number {i}\n')
print(f'Data written to {file_path}')
print('-'*40)
#-----------------------------------------------
print('reading from file')
#-----------------------------------------------
with open('sample_output.txt', 'r') as file: # open file in read mode
    content = file.read()
    print('File Content:')
    print(content)
print('-'*40)
#-----------------------------------------------
print('appending to file')
#-----------------------------------------------
with open(file_path, "a") as file:
    file.write("Hello, this is a new line appended to the file.\n")
    file.write('Appending data to file is done with "a" mode.\n')
print(f'Data appended to {file_path}')
print('-'*40)
#-----------------------------------------------
print('reading updated file content')
#-----------------------------------------------
with open(file_path, 'r') as file:
    content = file.read()
    print('Updated File Content:')
    print(content)
print('-'*40)
#-----------------------------------------------
print('write lines using writelines()')
#-----------------------------------------------
lines = [
    "I am Sujit.\n"
    "I love programming.\n"
    "Python is very powerful.\n"
]
with open(file_path, 'w') as file:
    file.writelines(lines)
print(f'Lines written to {file_path} using writelines()')
print('-'*40)
#-----------------------------------------------
print('reading line by line')
#-----------------------------------------------
with open(file_path, 'r') as file:
    for line in file:
        # print(line.strip())  # strip() to remove extra newlines
        print(line) # to show original line with newline character
print('-'*40)
#-----------------------------------------------
print('readlines() method')
#-----------------------------------------------
with open(file_path, 'r') as file:
    lines = file.readlines() # returns a list of lines
    print(lines)
print('-'*40)
#-----------------------------------------------
print('line indexing')
#-----------------------------------------------
with open(file_path, 'r') as file:
    lines = file.readlines()
    for i in range(len(lines)):
        print(f'Line {i+1}: {lines[i]}')
    for index, line in enumerate(lines):
        print(f'Line {index+1}: {line}')
print('-'*40)
#-----------------------------------------------
print('Alternate file reading without with statement')
#-----------------------------------------------
file = open(file_path, 'r')
content = file.read()
print(content)
file.close()  # remember to close the file - otherwise it may lead to memory leaks
#Computer may run out of file handles if too many files are left open
#This is why using 'with' statement is preferred as it automatically closes the file after the with block
print('-'*40)