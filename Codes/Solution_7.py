# ==========================================
# 7. Object-Oriented (Student CGPA Class)
# ==========================================
class Student:
    def __init__(self, name, matric_number, department, level, cgpa):
        self.name = name
        self.matric_number = matric_number
        self.department = department
        self.level = level
        self.cgpa = cgpa
        self.classification = self.calculate_class()
        
    def calculate_class(self):
        # Classify based on CGPA ranges provided in instructions
        if 4.50 <= self.cgpa <= 5.00:
            return "First Class"
        elif 3.50 <= self.cgpa <= 4.49:
            return "Second Class Upper"
        elif 2.40 <= self.cgpa <= 3.49:
            return "Second Class Lower"
        elif 1.50 <= self.cgpa <= 2.39:
            return "Third Class"
        elif self.cgpa < 1.50:
            return "Pass"
        else:
            return "Invalid CGPA"
            
    def display_information(self):
        print("-" * 30)
        print(f"Name: {self.name}")
        print(f"Matric Number: {self.matric_number}")
        print(f"Department: {self.department}")
        print(f"Level: {self.level}")
        print(f"CGPA: {self.cgpa:.2f}")
        print(f"Degree Class: {self.classification}")

# Create five student objects
student1 = Student("David Mark", "DTS/20/001", "Data Science", 200, 4.85)
student2 = Student("Sarah Connor", "DTS/20/002", "Data Science", 200, 3.80)
student3 = Student("Peter Pan", "DTS/20/003", "Data Science", 200, 2.95)
student4 = Student("Mary Jane", "DTS/20/004", "Data Science", 200, 1.90)
student5 = Student("Bruce Wayne", "DTS/20/005", "Data Science", 200, 1.20)

# Display their information
print("--- Student Classifications ---")
student_list = [student1, student2, student3, student4, student5]
for student in student_list:
    student.display_information()