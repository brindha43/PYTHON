class Student:
    def __init__(self, name, marks):
        self.name = name
        # Invalid marks ah handle pannu
        try:
            marks = int(marks)
            if marks < 0 or marks > 100:
                raise ValueError("Marks 0 to 100 kulla dhaan irukkanum")
            self.marks = marks
        except ValueError as e:
            print(f"{name} ku invalid marks: {e}")
            self.marks = None
        except TypeError:
            print(f"{name} ku marks number ah kudukanum")
            self.marks = None

    def calculate_grade(self):
        if self.marks is None:
            return "No Grade - Invalid Marks"

        if 90 <= self.marks <= 100:
            return "A"
        elif 75 <= self.marks <= 89:
            return "B"
        elif 50 <= self.marks <= 74:
            return "C"
        else:
            return "Needs improvement"

    def display(self):
        if self.marks is None:
            print(f"Name: {self.name} | Marks: Invalid | Grade: {self.calculate_grade()}")
        else:
            print(f"Name: {self.name} | Marks: {self.marks} | Grade: {self.calculate_grade()}")

# Extension: Pala students ah list la store pannu
students = [
    Student("Bindhu", 95),
    Student("Priya", 82),
    Student("Kavin", 65),
    Student("Ram", 40),
    Student("Divya", 120),  # Invalid - test ku
    Student("Anu", "abc"),  # Invalid - test ku
]

print("--- Student Results ---")
for s in students:
    s.display()