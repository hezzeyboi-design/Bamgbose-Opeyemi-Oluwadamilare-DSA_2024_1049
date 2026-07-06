import pandas as pd
import matplotlib.pyplot as plt

# Create a mock dataset since none was provided
data = {
    'Names': ['JOHN DOE', 'JANE SMITH', 'ALICE WONDER', 'BOB BUILDER', 'CHARLIE BROWN'],
    'Emails': ['john@gmail.com', 'jane@yahoo.com', 'alice@school.edu', 'bob@company.org', 'charlie@gmail.com'],
    'Math_Score': [88, 92, 75, 60, 95],
    'Science_Score': [85, 89, 80, 55, 98],
    'Time_Period': [1, 2, 3, 4, 5] # Simulating time for the line plot
}
df = pd.DataFrame(data)

# ==========================================
# 6(a). Pandas String Functions
# ==========================================
# Convert all names to lowercase
df['Names'] = df['Names'].str.lower()

# Extract domain names from email addresses
df['Domain'] = df['Emails'].str.split('@').str[1]

print("--- Manipulated DataFrame ---")
print(df[['Names', 'Emails', 'Domain']])

# ==========================================
# 6(b). Visualization
# ==========================================
# 1. Line plot of student marks over time
plt.figure(figsize=(8, 4))
plt.plot(df['Time_Period'], df['Math_Score'], marker='o', linestyle='-', color='b', label='Math')
plt.plot(df['Time_Period'], df['Science_Score'], marker='s', linestyle='--', color='g', label='Science')
plt.title("Student Marks Over Time")
plt.xlabel("Time Period")
plt.ylabel("Scores")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 2. Histogram of marks distribution (Combining Math and Science for distribution)
plt.figure(figsize=(8, 4))
all_marks = pd.concat([df['Math_Score'], df['Science_Score']])
plt.hist(all_marks, bins=5, color='purple', edgecolor='black')
plt.title("Distribution of Student Marks")
plt.xlabel("Marks Range")
plt.ylabel("Frequency")
plt.grid(axis='y')
plt.tight_layout()
plt.show()

# 3. Scatter plot comparing math vs science scores
plt.figure(figsize=(8, 4))
plt.scatter(df['Math_Score'], df['Science_Score'], color='red', s=100)
plt.title("Math Scores vs Science Scores")
plt.xlabel("Math Score")
plt.ylabel("Science Score")
plt.grid(True)
plt.tight_layout()
plt.show()