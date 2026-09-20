import numpy as np

"""#10. Insert, Append, and Delete elements in an array
arr = np.array([1, 2, 3, 4, 5])
print("Original array:", arr)

# Insert an element at a specific position
arr_inserted = np.insert(arr, 2, 10)  # Insert 10 at index 2 
#np.insert(arr, index, value) inserts the specified value at the specified index in the array
print("Array after insertion:", arr_inserted)

# Append an element to the end
arr_appended = np.append(arr, 6)
print("Array after appending:", arr_appended)

# Delete an element at a specific position
arr_deleted = np.delete(arr, 2)  # Delete element at index 2
#np.delete(arr, index) deletes the element at the specified index from the array
print("Array after deletion:", arr_deleted)
"""
#11. Stacking Arrays 
"""
**Definition:**
- `np.vstack()` stacks arrays **vertically** (row-wise), adding new rows.
- `np.hstack()` stacks arrays **horizontally** (column-wise), joining them side by side.

Both require the arrays to have compatible shapes along the axis that isn't being
stacked.

"""

x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

print("vstack (stack as rows):")
print(np.vstack((x, y)))

print("\nhstack (stack side by side):")
print(np.hstack((x, y)))

#12. Splitting Arrays 

"""## 12. Splitting Arrays

**Definition:**
- `np.split(arr, n)` splits an array into `n` equal-sized parts along a given axis.
- `np.hsplit(arr, n)` splits an array **horizontally** (column-wise) into `n` parts.
- `np.vsplit(arr, n)` splits an array **vertically** (row-wise) into `n` parts.
"""

arr = np.arange(1, 9)
print("Original:", arr)

split_parts = np.split(arr, 4)
print("\nnp.split into 4 equal parts:")
print(split_parts)

arr2d = np.arange(1, 17).reshape(4, 4)
print("\n2D array for hsplit/vsplit:")
print(arr2d)

print("\nnp.hsplit into 2 parts (column-wise):")
print(np.hsplit(arr2d, 2))

print("\nnp.vsplit into 2 parts (row-wise):")
print(np.vsplit(arr2d, 2))