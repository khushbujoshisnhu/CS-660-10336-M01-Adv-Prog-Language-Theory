def analyze_grades():

    # Clear input list makes data easy to find and edit
    grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]

    # Too many variables together can reduce readability
    total = 0
    count = 0
    highest = grades[0]
    lowest = grades[0]
    passing_count = 0

    # Additional counters for new feature
    a = b = c = f = 0

    # Simple loop structure is easy to understand
    for grade in grades:

        total += grade
        count += 1

        # Clear comparison for highest grade
        if grade > highest:
            highest = grade

        # Clear comparison for lowest grade
        if grade < lowest:
            lowest = grade

        # Easy pass condition to read
        if grade >= 70:
            passing_count += 1

        # Multiple if statements increase length slightly
        if grade >= 90:
            a += 1
        elif grade >= 80:
            b += 1
        elif grade >= 70:
            c += 1
        else:
            f += 1

    average = total / count
    pass_rate = (passing_count / count) * 100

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


if __name__ == "__main__":
    analyze_grades()