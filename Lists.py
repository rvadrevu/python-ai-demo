# List session practice

fruits = ["apple", "banana", "cherry", "apple"]
list1 = [42, "hello", True, [1, "hello"]]

# for fruit in fruits:
#     print(fruit)

# print(fruits)
# print(list1)
# print(fruits[1])
# print(len(fruits))
# print(type(list1[3]))
# print(type(fruits))
# print(type(list1))

# fruits.append("mango")
# print(fruits)

# fruits.remove("apple")
# print(fruits)

# fruits.remove("apple")
# print(fruits)

employee1 = {"name": "Ganesh", "id": 10, "isEmployee": True}
employee2 = {"name": "Ravi", "id": 11, "isEmployee": True}

employees = []

employees.append(employee1)
employees.append(employee2)

x=500
print(x)
if(x>5):
    for emp in employees:
        print(x)
        print(emp["name"])
        x=x+500
else:
    print("Nothing to print")

print(x)

# for key, value in employee1.items():
#     print(f"{key}: {value}")