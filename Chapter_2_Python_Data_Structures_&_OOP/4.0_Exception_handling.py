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
    print("Execution completed.")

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

"""

#this is the example of exception handling in python. It is used to handle errors that may occur during the execution of a program. The try block contains the code that may raise an exception, and the except block contains the code that will be executed if an exception occurs.
# The else block is executed if no exception occurs, and the finally block is always executed, regardless of whether an exception occurred or not. 

try:
    f = open ("sample1.txt","r")
except FileNotFoundError: #exception handling for file not found error
    print("Error: File not found.")
except Exception as e: #general exception handling
    print(f"An error occurred: {e}")
else:  # Execute if no exception occurred
    print("File opened successfully.") 
    f.read()
finally: # yo chai error aaye ni naaaye ni run huncha
    print("Execution completed.")
