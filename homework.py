import numpy as np

# Create a 1D NumPy array with integers from 0 to 9
arr = np.linspace(0, 9, 10, dtype=int)
print("Original array:", arr)

# Replace all odd numbers with -1
arr_modified = arr.copy()
arr_modified[arr_modified % 2 != 0] = -1
print("Array with odd numbers replaced:", arr_modified)

# Reshape the array into a 2D array with 2 rows
arr_2d = arr.reshape(2, 5)
print("2D array (2 rows):\n", arr_2d)

# Calculate the sum of all even numbers in the original array
sum_even = np.sum(arr[arr % 2 == 0])
print("Sum of all even numbers:", sum_even)