import requests

# Download a web page
# response = requests.get("https://api.github.com")
# print(response.status_code)  # Should print 200
# print("hello world")
"""
This is multiline comments
"""
name = "anil" # this is one line comment
age = 40
name = "soniya"

user_age = 25
print(user_age) 
print(name)
name
name = "anil"
# 2age = 30

total = 5 + 6
print(total)
string = "My name is anil"

first_name = "Anil"
last_name = "nemkul"
full_name = ""

full_name = first_name + " " + last_name
print(full_name)
age = 18
is_18 = age >= 20

print(10 + 3 )
print(10 - 3)
print(10 * 3)
print(10 / 3)
print(10 // 3)
print(10 ** 6)
result = (10 * 3) - 3

age = 25
has_license = True

can_drive = age >= 60 and has_license
print(can_drive)
string = f"Hi my name is {name}"
temperature = 24
if temperature > 30:
    print("Its very hot!")
if temperature > 25:
    print("It is hot")
else:
    print("Its nice weather!")

score = 80
if score >= 90:
    print("A - Excelent")
elif score >= 80:
    print("B -Good job")
elif score >= 70:
    print("C - Keep it up")
else:
    print("F- Need improvement")

has_ticket = True
age = 20

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Needs supervision!")
else:
    print("Please buy a ticket!")

for i in range(5):
    print(i)

for i in range(1, 10):
    print(i)

for i in range(0 ,10, 2):
    print(i)


age = 25
has_license = False
my_list = ["Alice" , 25, age, True, has_license ]
name = my_list[0]
age= my_list[1]
has_license = my_list[-1]
my_list[0] = "Dave"
my_list.append("Alice")
my_list.remove("Alice")
my_list.insert(2, "Alice")

person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}
person["name"] = "Dave"
person["has_licence"] = True
del person["has_licence"]


# Empty tuple
empty = ()

#Tuple with items
point = (3, 5)
colors = ("red", "green", "blue")
colors[0]

colors = {"red", "blue"}

# Add items
colors.add("green")
print(colors)  # {'red', 'blue', 'green'}

# Remove items
colors.remove("blue")    # Error if not found
colors.discard("yellow") # No error if not found

# Check membership
if "red" in colors:
    print("Red is available")

names = ["Alice", "Bob", "Alice", "Charlie", "Bob"]
unique_names = list(set(names))
print(unique_names)  # ['Alice', 'Bob', 'Charlie']

# python function
def check_weather():
    temperature = 30
    if temperature > 25:
        print("Its very hot")
    else:
        print("its very nice weather")

check_weather()        


def check_weather():
    temperature = 30
    if temperature > 25:
        print("Its very hot")
    else:
        print("its very nice weather")

check_weather()  


def greet_anil():
    print("hello, anil!")

greet_anil()

def greet(first_name, last_name="shrestha"):
    print(f"Hello, {first_name} {last_name}")

greet(first_name ="anil", last_name= "Nemkul")
greet(first_name="sunil")

def greet(first_name = "Anil", last_name = "Nemkul"):
    print(f"Hello, {first_name} {last_name}")

greet(first_name="sunil")

def calculate_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

calculate_total(price=100, tax_rate=0.08, discount=10)

# python return

def add_print(a,b):
    print(a+b)
add_print(a = 5, b = 6)

def add_return(a,b):
    return(a+b)
return_result = add_return(a = 5, b = 6)
return_result + 50

def double(number):
    return number * 2

# store in variable
result = double(5)

# use in expressions

total = double(5) + double(10)

print(double(20))
# use in conditions

if double(20) > 20:
    print("its huge number")


def simple_function():
    numbers = [1, 2, 3, 4, 5]
    first_number = numbers[0]
    last_number = numbers[-1]
    return first_number, last_number
f, l = simple_function()

print(f)
print(l)

import datetime
today = datetime.date.today()
print(today)

import os
current_dir = os.getcwd()
print(current_dir)

respond = requests.get("https://api.example.com/data")
data = respond.json()



import pandas as pd

data = {
    "name" : ["Anil", "Soniya", "Eraya"],
    "age" : [38, 33, 2],
    "city": ["Preston", "Ormskirk", "Southport"]
}

df = pd.DataFrame(data)
print(df)








 
    




