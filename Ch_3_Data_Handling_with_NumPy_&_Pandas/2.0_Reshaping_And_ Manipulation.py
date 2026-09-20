"""## Reshaping & Manipulation

**Definition:** Reshaping changes how the same underlying data is organised into
rows/columns/dimensions, without changing the data itself or the total number of
elements.

### Reshape

**Definition:** `array.reshape(new_shape)` returns a view of the array with a new
shape, as long as the new shape holds the same total number of elements as the
original.

"""
import numpy as np

a = np.arange(1, 13)  # Create a 1D array with values from 1 to 12
b = a.reshape(3, 4)  # Reshape to a 3x4 array
print("Original 1D array:\n", a)
print("\nReshaped to 3x4 array:\n", b)


#flatten() function returns a copy of the array collapsed into one dimension.
c = b.flatten()
print("\nFlattened array:\n", c)

#stacking arrays vertically and horizontally
x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6], [7, 8]])
v_stacked = np.vstack((x, y))  # Stack vertically
h_stacked = np.hstack((x, y))  # Stack horizontally
print("\nVertically stacked array:\n", v_stacked)
print("\nHorizontally stacked array:\n", h_stacked)


