from functools import reduce

# Input list is clearly separated
grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]

# Built-in functions improve readability
count = len(grades)
average = sum(grades) / len(grades)
highest = max(grades)
lowest = min(grades)

# Functional filtering is compact and clean
passing = list(filter(lambda x: x >= 70, grades))
pass_rate = (len(passing) / len(grades)) * 100

# Lambda expressions may be harder for beginners to understand
a = len(list(filter(lambda x: x >= 90, grades)))
b = len(list(filter(lambda x: 80 <= x < 90, grades)))
c = len(list(filter(lambda x: 70 <= x < 80, grades)))
f = len(list(filter(lambda x: x < 70, grades)))

print("Grade Analysis Results:")
print(f"Total students: {count}")
print(f"Average grade: {average:.1f}")
print(f"Highest grade: {highest}")
print(f"Lowest grade: {lowest}")
print(f"Pass rate: {pass_rate:.1f}%")
print(f"A Grades: {a}")
print(f"B Grades: {b}")
print(f"C Grades: {c}")
print(f"F Grades: {f}")