"""
## Indexing & Slicing

**Definition:** Indexing retrieves a single element by its position, while slicing
retrieves a sub-range of elements. NumPy extends Python's familiar `[start:stop:step]`
slicing syntax to work across multiple dimensions.

### 1D Indexing

**Definition:** In a 1D array, `arr[i]` accesses the element at position `i` (0-based),
and negative indices count backward from the end (`arr[-1]` is the last element)."""

import numpy as np

#1D Indexing Example and Slicing Example
arr = np.array([10, 20, 30, 40, 50])
print("Original array:", arr)
print("Element at index 2:", arr[2])  # Accessing the third element (30)
print("Element at index -1 (last element):", arr[-1])  # Accessing the last element (50)
print("Slice from index 1 to 4:", arr[1:4])  # Accessing elements at indices 1, 2, and 3

#2D Indexing Example and Slicing Example
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("\nOriginal 2D array:\n", arr_2d)
print("Element at row 1, column 2:", arr_2d[1, 2])  # Accessing the element at second row, third column (6)
print("Slice from row 0 to 2, column 1 to 3:", arr_2d[0:2, 1:3])  # Accessing elements in a sub-range - prints [[2 3]]
