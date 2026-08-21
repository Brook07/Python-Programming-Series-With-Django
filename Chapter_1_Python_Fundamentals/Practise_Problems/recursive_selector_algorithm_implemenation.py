arr = [4, 3, 5, 6, 7, 8, 9, 10]

def recursive_selector(arr, i=0):
    # Base case
    if i >= len(arr) - 1:
        return arr

    # Find the index of the minimum element
    min_index = i

    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j

    # Swap
    arr[i], arr[min_index] = arr[min_index], arr[i]


    # Recursive call for the remaining part
    return recursive_selector(arr, i + 1)


sorted_arr = recursive_selector(arr)

print("Sorted array:", sorted_arr)