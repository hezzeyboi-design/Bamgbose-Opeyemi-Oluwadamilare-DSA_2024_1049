# ==========================================
# 4(a). The type() function
# ==========================================
"""
The purpose of the type() function in Python is to return the data type 
(class) of the object passed to it. It is used for type checking.
"""
print("--- type() Outputs ---")
print("type(10):", type(10))           # <class 'int'>
print("type(10.5):", type(10.5))       # <class 'float'>
print("type(True):", type(True))       # <class 'bool'>
print("type('hello'):", type("hello")) # <class 'str'>


# ==========================================
# 4(b). Operator Precedence
# ==========================================
"""
Operator precedence determines the order in which operators are evaluated.
Python follows PEMDAS order: 
1. Parentheses
2. Exponentiation (**)
3. Multiplication/Division/Floor Division/Modulus (*, /, //, %)
4. Addition/Subtraction (+, -)

Evaluating: 3 + 4 * 2 ** 2 - 1
Step 1: Exponentiation (2 ** 2 = 4)       => 3 + 4 * 4 - 1
Step 2: Multiplication (4 * 4 = 16)       => 3 + 16 - 1
Step 3: Addition & Subtraction (L to R)   => 19 - 1
Result = 18
"""
result = 3 + 4 * 2 ** 2 - 1
print(f"\nEvaluation of 3 + 4 * 2 ** 2 - 1 is: {result}")


# ==========================================
# 4(c). Break vs Continue
# ==========================================
"""
'break' terminates the current loop entirely and execution resumes at the next statement outside the loop.
'continue' skips the rest of the code inside the loop for the current iteration only and moves to the next iteration.
"""
print("\n--- Continue Example (Skips 5) ---")
for i in range(1, 11):
    if i == 5:
        continue
    print(i, end=" ")

print("\n\n--- Break Example (Stops at 5) ---")
for i in range(1, 11):
    if i == 5:
        break
    print(i, end=" ")
print()