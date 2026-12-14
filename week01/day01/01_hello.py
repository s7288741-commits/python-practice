print("Hello, Python!")

name = "Priyal"        # str: text
age = 22                # int: whole number
height = 1.62           # float: decimal number
is_learning = True      # bool: True or False
print(type(name), type(age), type(height), type(is_learning))


# Arithmetic
print(7 + 2, 7 - 2, 7 * 2, 7 / 2)   # 9 5 14 3.5
print(7 // 2, 7 % 2, 2 ** 3)        # 3 1 8


# f-strings put variables inside text
print(f"{name} is {age} and learning Python.")

#Print three lines: your name, your city, and why you're learning Python.
print("Shreyal")
print("Pune")
print("I am learning Python daily to become strong in one language.")


#Ask the user for their name and birth year, then print how old they turn this year using an f-string.
print(input("What is your name?"))
print(input("What is your birth year?"))
print(f"You will turn {2024 - int(input('What is your birth year?'))} this year.")