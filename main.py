# Final homework version
import numpy as np

# 1. Create a 3x3 array with random integers from 1 to 100
array = np.random.randint(1, 101, (3, 3))

# 2. Calculate the sum of all elements
total_sum = np.sum(array)

# 3. Find max, min values and their indices
max_val, min_val = np.max(array), np.min(array)
max_idx = np.unravel_index(np.argmax(array), array.shape)
min_idx = np.unravel_index(np.argmin(array), array.shape)

# 4. Sort the array by rows
sorted_array = np.sort(array, axis=1)

# Output results
print("Array:\n", array)
print(f"Sum: {total_sum}")
print(f"Max: {max_val} at {max_idx}, Min: {min_val} at {min_idx}")
print("Sorted Array:\n", sorted_array)