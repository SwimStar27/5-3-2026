students = [
    ("Emma", 95, 88, 92),
    ("Liam", 87, 91, 85),
    ("Olivia", 93, 97, 90),
    ("Noah", 89, 84, 88)
]

print("Available Students:")
for i in range(len(students)):
    print(i + 1, "-", students[i][0])

choice = int(input("\nEnter the number of the student: "))

name, math, science, english = students[choice - 1]

print("\nStudent Report Card")
print("-------------------")
print("Name:", name)
print("Math:", math)
print("Science:", science)
print("English:", english)

average = (math + science + english) / 3
print("Average:", round(average, 2))