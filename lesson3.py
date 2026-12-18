# Function

def greet():
    print("Hello Umangini!")

greet()

# Function with parameters

def greet(name):
    print(f"Hello {name}!")

greet("Umangini")
greet("John")

# Functions with return values

def add(a, b):
    return a + b

result = add(10, 20)

print(result)

# Default & Keyword Arguments

def developer_profile(name, role="WordPress Developer"):
    print(f"Hello {name}!")
    print(f"Role: {role}")

developer_profile("Umangini")
developer_profile("John", "Python Developer")

developer_profile(role="AI Developer", name="Umangini")