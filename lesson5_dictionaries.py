
# Python Lesson 5 - Dictionaries

# 1. Creating a dictionary
developer = {
    "name": "Umangini",
    "role": "Senior WordPress Developer",
    "experience": 10,
    "company": "CoderKube Technologies"
}

print("Developer Profile:")
print(developer)


# 2. Accessing dictionary values
print("\nAccessing Values:")
print(developer["name"])
print(developer["role"])
print(developer["experience"])


# 3. Adding a new key
developer["skills"] = "WordPress, PHP, JavaScript"
print("\nAfter Adding Skills:")
print(developer)


# 4. Updating an existing key
developer["role"] = "WordPress Team Leader"
print("\nAfter Updating Role:")
print(developer)


# 5. Removing a key using pop()
developer.pop("company")
print("\nAfter Removing Company:")
print(developer)


# 6. Safe access using get()
print("\nAccessing Missing Key:")
print(developer.get("salary", "Not specified"))

# 7. Looping through a dictionary

employee = {
    "name": "Umangini",
    "role": "WordPress Team Leader",
    "experience": 10
}

# Print all keys
for key in employee:
    print(key)

# Print all values
for value in employee.values():
    print(value)

# Print both keys and values
for key, value in employee.items():
    print(f"{key}: {value}")

# 8. Nested dictionaries

employees = {
    "employee1": {
        "name": "John",
        "role": "WordPress Developer",
        "experience": 5
    },
    "employee2": {
        "name": "David",
        "role": "PHP Developer",
        "experience": 3
    },
    "employee3": {
        "name": "Sarah",
        "role": "Frontend Developer",
        "experience": 4
    }
}

# Print complete dictionary
print(employees)

# Access individual employee
print(employees["employee1"])

# Access individual employee details
print(employees["employee1"]["name"])
print(employees["employee2"]["role"])

# Update employee details
employees["employee1"]["experience"] = 6

# Add a new employee
employees["employee4"] = {
    "name": "Michael",
    "role": "Python Developer",
    "experience": 2
}

print(employees)