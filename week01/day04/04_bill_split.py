
total_bill = float(input("Enter the total bill amount: "))
people = int(input("Enter the number of people: "))

share = total_bill / people

print(f"Each person should pay: ₹{share:.2f}")
