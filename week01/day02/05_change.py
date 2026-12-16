
amount = int(input("Enter the amount in rupees: "))

notes100 = amount // 100
remaining = amount % 100

notes50 = remaining // 50
remaining = remaining % 50

notes10 = remaining // 10
remaining = remaining % 10

print("100 rupee notes:", notes100)
print("50 rupee notes:", notes50)
print("10 rupee notes:", notes10)
print("Amount left over:", remaining)
