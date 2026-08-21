"""
## Array Modification

**Definition:** Because NumPy arrays are mutable, you can change individual elements
after creation — but how a "copy" of an array behaves depends on whether it shares
memory with the original.

### Modify Elements

**Definition:** Assigning to `arr[index]` changes that element in place."""

import numpy as np

arr = np.array([10, 20, 30, 40, 50])
arr[2] = 99  # Change the third element (index 2) to 99
print("Modified array:", arr)  # Output: [10 20 99 40 50]

#Copy vs View
a = np.array([1, 2, 3, 4, 5])
b = a.copy()  # Create a copy of the array
c = a.view()  # Create a view of the array
a[0] = 99  # Modify the first element of the original array
print("Original array after modification:", a)  # Output: [99  2  3  4  5]
print("Copy of the array (b):", b)  # Output: [1 2 3 4 5] - remains unchanged
print("View of the array (c):", c)  # Output: [99  2  3  4  5] - reflects the change in the original array