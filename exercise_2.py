# Python Days 1–4 basics exercises


# DAY 1 – Variables & Printing

# TASK 1 – VARIABLE 1
name = "Biniam"
age = 30
is_student = True

print(name)
print(age)
print(is_student)

# TASK 2 – VARIABLE 2
country = "China"
population = 1_411_750_000
is_in_asia = True

print("Country:", country, "| Population:", population, "| In Asia:", is_in_asia)

# TASK 3 – VARIABLE 3
a = 10
b = 3

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
print("Quotient:", a / b)


# DAY 2 – More Variables Practice

# TASK 4 – VARIABLE 4
first_name = "Biniam"
last_name = "Abraha"
full_name = first_name + " " + last_name
print("Full name:", full_name)

# TASK 5 – VARIABLE 5
product_price = 19.99
product_quantity = 3
total_cost = product_price * product_quantity
print("Total cost:", total_cost)

# TASK 6 – VARIABLE 6
radius = 5
pi = 3.14159
circle_area = pi * (radius ** 2)
print("Circle area:", circle_area)

# TASK 7 – VARIABLE 7
birth_year = 1995
current_year = 2025
age = current_year - birth_year
print("Age:", age)

# TASK 8 – VARIABLE 8
celsius = 25
fahrenheit = celsius * 9/5 + 32
print(celsius, "°C is", fahrenheit, "°F")

# TASK 9 – VARIABLE 9
kilometers = 12
meters = kilometers * 1000
print(kilometers, "km is", meters, "meters")

# TASK 10 – VARIABLE 10
monthly_salary = 2500
yearly_salary = monthly_salary * 12
print("Yearly salary:", yearly_salary)

# DAY 3 – Methods & String Manipulation

# TASK 11 – METHODS 1
def square(number):
    return number * number

print("Square of 4:", square(4))

# TASK 12 – METHODS 2
def print_name_age(name, age):
    print(f"My name is {name} and I am {age} years old.")

print_name_age("Biniam", 30)

# TASK 13 – METHODS 3
def multiply(x, y):
    return x * y

print("3 * 5 =", multiply(3, 5))

# TASK 14 – METHODS 4
def is_even(number):
    if number % 2 == 0:
        print(number, "is even")
    else:
        print(number, "is odd")

is_even(10)
is_even(7)

# TASK 15 – METHODS 5
def max_of_three(a, b, c):
    return max(a, b, c)

print("Largest of 3, 7, 5 is", max_of_three(3, 7, 5))

# TASK 16 – STRING MANIPULATION
text = " Python programming is awesome! "

stripped = text.strip()
length = len(stripped)
upper = stripped.upper()
replaced = stripped.replace("awesome", "powerful")

print("Original:", repr(text))
print("Stripped:", repr(stripped))
print("Length:", length)
print("Uppercase:", upper)
print("Replaced:", replaced)

# TASK 17 – ADVANCED STRING MANIPULATION
email = "biniam.eu@gmail.com"

username = email.split("@")[0]
domain = email.split("@")[1]

print(f"Email username: {username}")
print(f"Email domain: {domain}")

# DAY 4 – Math Operators

# TASK 18
x = 9
y = 4

print("x + y =", x + y)
print("x - y =", x - y)
print("x * y =", x * y)
print("x / y =", x / y)
print("x % y =", x % y)

# TASK 19 – Counter
counter = 0
counter += 1
counter += 1
counter += 1
counter -= 1
counter -= 1
print("Counter result:", counter)

# TASK 20 – FREE EXERCISE (mini program)
def bmi(weight_kg, height_m):
    """Return Body Mass Index."""
    return weight_kg / (height_m ** 2)

person_name = "Biniam"
person_weight = 71
person_height = 1.76

person_bmi = bmi(person_weight, person_height)
message = f"{person_name}'s BMI is {person_bmi:.1f}"
print(message.upper())
