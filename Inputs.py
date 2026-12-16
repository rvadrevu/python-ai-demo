# Inputs & File Handling

# print("Let's take input and print it")

# name=input("Enter your name: ")

# print(f"Hi, {name}", name)

def process_lower(FileInput):
    print("I am in process lower function")
    lowerCase=FileInput.lower()
    return lowerCase

def process_upper(FileInput):
    print("I am in process upper function")
    upperCase=FileInput.upper()
    return upperCase


# Open the file

fileName = input("Enter the File Name: ")

file=open(f"{fileName}","r")

# read the file

content = file.read()

print("Raw Content ", content)

if len(content) <= 100:
    print("Lower Case Content: ", process_lower(content))
else:
    print("Upper Case Content: ", process_upper(content))

# file=open(fileName,"r")
# content = file.read()

# print(content)