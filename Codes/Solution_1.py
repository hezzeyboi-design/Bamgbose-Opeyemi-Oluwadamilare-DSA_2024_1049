# ==========================================
# 1(a). Decision Making (Grading System)
# ==========================================
def calculate_grade():
    scores = []
    # Accept scores for five courses
    for i in range(1, 6):
        score = float(input(f"Enter score for course {i}: "))
        scores.append(score)
    
    # Calculate average
    average_score = sum(scores) / len(scores)
    
    # Assign grade based on average
    if 70 <= average_score <= 100:
        grade = "A"
    elif 60 <= average_score <= 69:
        grade = "B"
    elif 50 <= average_score <= 59:
        grade = "C"
    elif 45 <= average_score <= 49:
        grade = "D"
    elif 40 <= average_score <= 44:
        grade = "E"
    else:
        grade = "F"
        
    print("\n--- Student Results ---")
    print(f"Individual Scores: {scores}")
    print(f"Average Score: {average_score:.2f}")
    print(f"Final Grade: {grade}")

# Uncomment below to run the grading function
# calculate_grade()


# ==========================================
# 1(b). Data Structures Demonstration
# ==========================================
print("\n--- Data Structures ---")
my_list = [1, 2, 3, "Python"]      # Mutable, ordered
my_tuple = (1, 2, 3, "Data")       # Immutable, ordered
my_dict = {"name": "John", "age": 20} # Key-value pairs
my_set = {1, 2, 3, 3, 4}           # Unique elements, unordered

print(f"List: {my_list}\nTuple: {my_tuple}\nDict: {my_dict}\nSet: {my_set}")


# ==========================================
# 1(c). Type Conversion & Prime Numbers
# ==========================================
print("\n--- Type Conversion ---")
num_str = "25"
num_int = int(num_str)      # String to Integer
num_float = float(num_int)  # Integer to Float
str_back = str(num_float)   # Float to String
print(f"Int: {num_int}, Float: {num_float}, String: '{str_back}'")

print("\n--- Prime Numbers (1 to 100) ---")
for num in range(1, 101):
    if num > 1: # Prime numbers are greater than 1
        for i in range(2, int(num ** 0.5) + 1):
            if (num % i) == 0:
                break
        else:
            print(num, end=" ")
print() # newline