# 1. This is the decorator (the wrapper)
def add_stars(original_function):
    def wrapper():
        print("*** STARTS HERE ***")
        original_function()            # Runs your original function
        print("*** ENDS HERE ***")
    return wrapper

# 2. We use the '@' symbol to apply the decorator
@add_stars
def say_hello():
    print("Hello, world!")

# 3. Call the function
say_hello()
