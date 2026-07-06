# ==========================================
# 2. File Handling
# ==========================================
def count_words_in_file(input_filename, output_filename):
    try:
        # Read the text file
        with open(input_filename, 'r') as file:
            content = file.read()
            word_count = len(content.split())
        
        # Write the result to another file
        with open(output_filename, 'w') as file:
            file.write(f"The number of words in {input_filename} is: {word_count}\n")
            
        print(f"Word count ({word_count}) successfully written to {output_filename}")
        
    except FileNotFoundError:
        # Handle exceptions when the file does not exist
        print(f"Error: The file '{input_filename}' does not exist. Please create it first.")

# Test the file handling (will trigger exception if input.txt is missing)
count_words_in_file("input.txt", "output.txt")


# ==========================================
# 2. Object-Oriented Programming
# ==========================================
class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks
        
    def calculate_grade(self):
        average = sum(self.marks) / len(self.marks) if self.marks else 0
        if average >= 70: return 'A'
        elif average >= 60: return 'B'
        elif average >= 50: return 'C'
        else: return 'F'

# Inheritance: Extend the class
class GraduateStudent(Student):
    def __init__(self, name, roll_number, marks, research_topic):
        # Call the parent constructor
        super().__init__(name, roll_number, marks)
        self.research_topic = research_topic
        
    def display_info(self):
        grade = self.calculate_grade()
        print(f"Name: {self.name}, Roll No: {self.roll_number}")
        print(f"Research Topic: {self.research_topic}, Grade: {grade}")

# Test OOP
grad_student = GraduateStudent("Alice", "GS001", [85, 90, 78], "Machine Learning")
grad_student.display_info()