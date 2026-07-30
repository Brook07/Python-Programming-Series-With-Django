"""#Exception Handling in Python

try:
    # Code that might raise an exception
    result = 10 / a
except ZeroDivisionError:
    # Handle the specific exception
    print("Error: Division by zero is not allowed.")
except Exception as e: #Exception is built in class in python which is the base class for all exceptions
    # Handle any other exception
    print(f"An error occurred: {e}")
else:
    # Execute if no exception occurred
    print(f"Result: {result}")
finally:
    # Always execute
    print("Execution completed.")"""

#else
try:
    f = open("non_existent_file.txt", "r")
except FileNotFoundError:
    print("Error: File not found.")
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print("File opened successfully.")
    f.read()