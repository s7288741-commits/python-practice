total = int(input("Enter a number of seconds: "))
hours = total // 3600
leftover = total % 3600
minutes = leftover // 60
seconds = leftover % 60
print(f"{total} seconds = {hours} h {minutes} min {seconds} s")