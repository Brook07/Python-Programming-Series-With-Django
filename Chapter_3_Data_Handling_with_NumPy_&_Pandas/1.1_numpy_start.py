import numpy as np

"""
#1. Basic list average calculation 

tempratures = [32, 35, 30, 29, 28, 31, 33]
average_temp = sum(tempratures) / len(tempratures)
print   ("Average temperature using basic list calculation:", average_temp)

#2. Average calculation using NumPy
np_temperatures = np.array(tempratures)
average_temp_np = np.mean(np_temperatures)
print("Average temperature using NumPy:", average_temp_np)

#3. Creating a filled array

filled_array = np.full((3, 4), 7) 
print("Filled array:\n", filled_array) #gives a 3x4 array filled with the value 7

#4. Creating a sequence of numbers using np.arange

array_sequence = np.arange(0, 10, 2) #np.arrange(start, stop, step) creates an array of numbers from start to stop (exclusive) with a specified step size
print("Array sequence using np.arange:", array_sequence) #gives an array of numbers from 0 to 10 with a step of 2

#5. Creating a identity matrix using np.eye
identity_matrix = np.eye(3) #np.eye(n) creates an n x n identity matrix
print("Identity matrix using np.eye:\n", identity_matrix) #gives a 3x3 identity matrix

#6. Creating a random array using np.random.rand
random_array = np.random.rand(2, 3) #np.random.rand(d0, d1, ..., dn) creates an array of the given shape and populates it with random samples from a uniform distribution over [0, 1)
print("Random array using np.random.rand:\n", random_array) #gives a 2x3 array with random values between 0 and 1

#7. Array data type conversion using np.astype
array_int = np.array([1, 2, 3, 4, 5])
array_float = np.array([1.1, 2.2, 3.3, 4.4, 5.5]) #np.astype(dtype) converts the array to the specified
print("array_int:", array_int.dtype) #gives an array of integers
print("array_float:", array_float.dtype) #gives an array of floats

#7. Array data type conversion using np.astype
array_int = np.array([1, 2, 3, 4, 5])
array_float = array_int.astype(float) #np.astype(dtype) converts the array to the specified data type
print("array_int:", array_int.dtype) #gives an array of integers
print("array_float:", array_float.dtype) #gives an array of floats      

#8. Array mathematical operations using NumPy
array_a = np.array([1, 2, 3, 4, 5])
print("array_a + 5:", array_a + 5) #adds 5 to each element of the array
print("array_a * 2:", array_a * 2) #multiplies each element of the array by 2   
print("array_a ** 2:", array_a ** 2) #raises each element of the array to the power of 2"""

#9. Aggregration funciton 
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Sum of all elements in arr:", np.sum(arr)) #gives the sum of all elements in the array
print("Mean of all elements in arr:", np.mean(arr)) #gives the mean of all elements in the array
print("Standard deviation of all elements in arr:", np.std(arr)) #gives the standard deviation of all elements in the array
print("Minimum value in arr:", np.min(arr)) #gives the minimum value in the array
print("Maximum value in arr:", np.max(arr)) #gives the maximum value in the array
print ("Median value in arr:", np.median(arr)) #gives the median value in the array
print ("Variance of all elements in arr:", np.var(arr)) #gives the variance of all elements in the array

#10. ravel() function vs flatten() function
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

raveled_arr = arr_2d.ravel() #ravel() function returns a flattened 1D array without making a copy of the original array
flattened_arr = arr_2d.flatten() #flatten() function returns a flattened 1D array and makes a copy of the original array

print ("Original 2D array:\n", arr_2d)

print("Raveled array:", raveled_arr) #gives a 1D array of all elements in the original 2D array
print("Flattened array:", flattened_arr) #gives a 1D array of all elements in the original 2D array 

raveled_arr[0] = 10 #modifying the first element of the raveled array
print ("Modified raveled array:", raveled_arr) #gives a 1D array with the first element modified to 10

# ...while flatten() is a copy (original stays unchanged)
flattened_arr[0] = 20 #modifying the first element of the flattened array
print ("Modified flattened array:", flattened_arr) #gives a 1D array with the first element modified to 20
print ("Original 2D array after modifying raveled and flattened arrays:\n", arr_2d) #shows that the original 2D array is modified after modifying the raveled array but not after modifying the flattened array