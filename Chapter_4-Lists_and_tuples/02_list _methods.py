places = ["pokhara", "dhulikhel", "kathmandu", "banepa", "bhaktapur", "lalitpur"]
print(places)

places.append("illam") #add at the end of the list 
print(places)

numbers = [3,4,99,53,7,75,77,199]

numbers.sort() # sorts the given list based on ascending order
print(numbers)

numbers.reverse() # prints the numbers in reverse order of above sorted list
print(numbers)

numbers.insert(1,55) #insert 55 in the index 1 of the above list
print(numbers)

value = numbers.pop(7) # deletes the item at index 7 in the list
print(numbers)
print("The removed item in the list is : ", value)

numbers.remove(3) # removes the item "3" from the list  
print(numbers)