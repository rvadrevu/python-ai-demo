def greet(name):
    print("Welcome to the Python Programming",name)
    # print("Get Ready for an exciting journey")

# greet("Ganesh")
# greet("Ravi")
# greet("Nikhita")
# greet(1)


def calc_total(price, quantity, discount):
    total = price*quantity
    result = total - discount
    return result

result = calc_total(500,20,1000)

# print(result)


def calc_average(name, english, maths, science):
    average = (english + maths + science) / 3
    return average

Name = "Ravi"
print(Name,"average is",calc_average(Name,70,80,90))

def calc_total_average(english: float, maths: float, science: float) -> tuple:
    total = (english + maths + science)
    average = (english + maths + science) / 3
    return total, average


print(type(calc_total_average(70,80,90)))

result = calc_total_average(70,80,90)

print(result[1])

# making function to take dynamic number of parameters is dynamic args

def calc_total_expenses1(*args):
    print(args)
    return sum(args)


print(calc_total_expenses1(2,3,10))

# Kargs is useful for taking arguments as dictionary


def calc_total_expenses(**Kargs):
    total=0
    print(Kargs)
    for key, value in Kargs.items():
        total += value
    return total

print(calc_total_expenses(rent=1000, phonebill=200, waymo=20))