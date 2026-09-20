#Broadcasting and vectorization 
import numpy as np
"""
## Broadcasting & Vectorisation

**Definition:** Broadcasting is NumPy's rule for performing arithmetic between arrays
of different (but compatible) shapes — the smaller array is conceptually "stretched"
to match the larger one without actually copying data.Broadcasting means NumPy automatically adjusts smaller arrays so that operations can be performed between arrays of different shapes.



Vectorisation means applying afunction to an entire array at once instead of looping element-by-element, which is
both faster and more concise.
"""




A = np.array([[1, 2, 3], [4, 5, 6]])
B = np.array([1,2,3])

print(A + B) # print([[ 2  4  6], [ 5  7  9]])


c = np.array([1,2,3])
d = 3
print(c * d) # print([3 6 9])


e = np.array([1, 2, 3, 4, 5, 6])
result = []

for i in range(len(e)):
    result.append(e[i] * 3)

print(result) #print([3, 6, 9, 12, 15, 18])


"""### Vectorised Calculation

**Definition:** NumPy's mathematical functions (like `np.sin()`) are vectorised —
calling `np.sin(x)` on an array `x` applies the sine function to every element at
once and returns an array of results, rather than requiring a loop."""

