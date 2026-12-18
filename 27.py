def greet_learner(name: str) -> str:
    """ Return a personalized welcome message"""
    return f"Hello, {name}! Welcome to the learning platform."
def add_and_print(a, b):
    print("printed inside function:", a + b)

def add_and_return(a, b):
    return a + b
def multiply_and_return(a, b):
    return a * b
msg = greet_learner("karthik")
print(msg)

val1 = add_and_print(5, 3)
val2 = add_and_return(5, 3)
val3 = multiply_and_return(5, 2)
print("Return from add_and_return:", val1)
print("Return from add_and_return:", val2, "| Doubled :", val2 * 2)
print("Return from multiply_and_return:", val3)