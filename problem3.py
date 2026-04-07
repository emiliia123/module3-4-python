last_name = input("Enter last name: ")
midterm = float(input("Enter midterm score: "))
final = float(input("Enter final exam score: "))

total = midterm * 0.4 + final * 0.6

print("Student:", last_name)
print("Total exam points:", format(total, ".2f"))