"""
## Handling Missing Values

**Definition:** Missing numeric data in NumPy is represented as `NaN` ("Not a
Number"). NumPy provides dedicated functions to detect, replace, and safely compute
statistics on arrays that contain `NaN` values.

### NaN Detection

**Definition:** `np.isnan(arr)` returns a boolean array marking `True` wherever the
corresponding element is `NaN`.
"""
import numpy as np

data = np.array([10.0, np.nan, 30.0, np.nan])
print(np.isnan(data))

"""### Replace Missing Values

**Definition:** `np.nan_to_num(arr, nan=value)` returns a new array where every
`NaN` has been replaced with the given `value`."""

clean = np.nan_to_num(data, nan=0.0)
print(clean) # print([10.  0. 30.  0.])


"""### Mean Ignoring NaN

**Definition:** `np.nanmean(arr)` computes the mean while ignoring `NaN` values
entirely, rather than letting them make the whole result `NaN`."""
print(np.nanmean(data)) # print(20.0)
#it is equivalent to np.mean(clean) and it gives the mean of the non-NaN values in the original array.