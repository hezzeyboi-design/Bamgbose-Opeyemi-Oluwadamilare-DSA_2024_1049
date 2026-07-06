import math

# ==========================================
# 5(i). Functions & Slicing Explanation
# ==========================================
"""
What is a function?
A function in Python is a reusable block of organized code that is used to perform 
a single, related action. It only runs when it is called.

String Slicing Syntax: [start:stop:step]
- start: The starting index (inclusive). Defaults to 0.
- stop: The ending index (exclusive). Defaults to the length of the string.
- step: The amount by which the index increases. Defaults to 1.
"""

s = "Python Programming"

# Slices to obtain specific parts
word_python = s[0:6]            # "Python"
word_programming = s[7:]        # "Programming"
every_second = s[::2]           # Every second character
reverse_string = s[::-1]        # The string in reverse

print("--- String Slicing ---")
print(f"Original: '{s}'")
print(f"'Python': {word_python}")
print(f"'Programming': {word_programming}")
print(f"Every second char: {every_second}")
print(f"Reversed: {reverse_string}")


# ==========================================
# 5(ii). Math Module Demonstration
# ==========================================
print("\n--- Math Module Demo ---")
radius = 5
# Using import math (math.pi) to calculate area of a circle
area = math.pi * (radius ** 2)
print(f"The area of a circle with radius {radius} is: {area:.2f}")