
number = int(input("Enter a 3-digit number: "))

digit1 = number // 100
digit2 = (number // 10) % 10
digit3 = number % 10

total = digit1 + digit2 + digit3

print("Sum of digits:", total)
