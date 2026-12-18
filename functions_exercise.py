# Developer Greeting

def developer_profile(name, role):
    print(f"Hello {name}!")
    print(f"You are a {role}")

developer_profile("Umangini","Senior WordPress Developer & Team Leader")

# Calculate square

def calculate_square(number):
    return number*number

square_number = calculate_square(5)
print(f"Square of 5 is: {square_number}")

# Check even odd

def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

num = int(input("Enter a number"))

even_odd = check_even_odd(num)
print(even_odd)

# Calculate Discount

def calculate_discount(price, discount=10):
    discounted_price = price*discount/100
    return price - discounted_price

print(calculate_discount(1000))
print(calculate_discount(1000, 20))
print(calculate_discount(price=2000, discount=15))