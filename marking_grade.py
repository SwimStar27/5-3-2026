student = ("Emma", 78, 65, 82)

name, math, science, english = student

total = math + science + english
average = total / 3

print("Student:", name)
print("Average Marks:", round(average, 2))

if average >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)