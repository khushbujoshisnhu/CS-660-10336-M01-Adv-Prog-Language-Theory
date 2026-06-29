class GradeAnalyzer:

    # Constructor neatly stores grade data
    def __init__(self, grades):
        self.grades = grades

    # Separate methods improve maintainability
    def count(self):
        return len(self.grades)

    def average(self):
        return sum(self.grades) / len(self.grades)

    def highest(self):
        return max(self.grades)

    def lowest(self):
        return min(self.grades)

    def pass_rate(self):
        passing = sum(1 for g in self.grades if g >= 70)
        return (passing / len(self.grades)) * 100

    # Easy to extend by adding new method
    def grade_distribution(self):
        a = sum(1 for g in self.grades if g >= 90)
        b = sum(1 for g in self.grades if 80 <= g < 90)
        c = sum(1 for g in self.grades if 70 <= g < 80)
        f = sum(1 for g in self.grades if g < 70)
        return a, b, c, f

    # Slightly longer structure than other versions
    def print_results(self):
        a, b, c, f = self.grade_distribution()

        print("Grade Analysis Results:")
        print(f"Total students: {self.count()}")
        print(f"Average grade: {self.average():.1f}")
        print(f"Highest grade: {self.highest()}")
        print(f"Lowest grade: {self.lowest()}")
        print(f"Pass rate: {self.pass_rate():.1f}%")
        print(f"A Grades: {a}")
        print(f"B Grades: {b}")
        print(f"C Grades: {c}")
        print(f"F Grades: {f}")


# Clear data setup outside class
grades = [85, 92, 78, 96, 88, 73, 91, 87, 94, 82]

# Object creation clearly shows usage
analyzer = GradeAnalyzer(grades)
analyzer.print_results()