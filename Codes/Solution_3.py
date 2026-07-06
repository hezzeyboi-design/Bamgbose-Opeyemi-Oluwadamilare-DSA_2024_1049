import numpy as np

# Create a NumPy array of shape (5,5) filled with random integers between 1-100
arr = np.random.randint(1, 101, size=(5, 5))
print("Original 5x5 Array:\n", arr)

# Indexing and slicing: Extracting the top-left 3x3 sub-array
sub_array = arr[0:3, 0:3]
print("\nSliced 3x3 Array (Top-Left):\n", sub_array)
print("Element at row 2, col 3:", arr[1, 2]) # Indexing

# Boolean indexing to filter values greater than 50
filtered_arr = arr[arr > 50]
print("\nValues greater than 50:\n", filtered_arr)

# Transpose the array
transposed_arr = arr.T
print("\nTransposed Array:\n", transposed_arr)

# Use universal functions
sqrt_arr = np.sqrt(arr)
mean_val = np.mean(arr)
std_val = np.std(arr)

print("\nSquare Root of Array:\n", np.round(sqrt_arr, 2))
print(f"\nMean of Array: {mean_val:.2f}")
print(f"Standard Deviation of Array: {std_val:.2f}")