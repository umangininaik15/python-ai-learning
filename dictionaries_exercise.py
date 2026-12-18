# Task 1 – Employee profile

# Create a dictionary named employee containing:
# - name: Umangini
# - role: Senior WordPress Developer
# - experience: 10
# - company: CoderKube Technologies
# Print the employee's name, role and company separately.

employee = {
    "name": "Umangini", 
    "role": "Senior WordPress Developer", 
    "experience": 10,
    "company": "CoderKube Technologies" 
}
print(employee["name"])
print(employee["role"])
print(employee["company"])

# Task 2 – Update employee details
# - Change the role to WordPress Team Leader.
# - Add a new key called skills with the value WordPress, PHP, JavaScript.
# - Print the updated dictionary.

employee["role"] = "WordPress Team Leader"
employee["skills"] = "WordPress, PHP, Javascript"
print(employee)

# Task 3 – Remove a detail
# - Remove the company key using pop().
# - Print the updated dictionary.

employee.pop("company")
print(employee)

# Task 4 – Safe access
# Try accessing a key called salary using get().
# Print Not specified if the key doesn't exist.

print(employee.get("salary","Not specified"))

# Task 5 - Dictionary Loops
# 1. Print all dictionary keys using a loop.
# 2. Print all dictionary values using a loop.
# 3. Print each key and value together in this format:

website = {
    "name": "My Portfolio",
    "platform": "WordPress",
    "pages": 8,
    "status": "Active"
}

for key in website:
    print(key)

for value in website.values():
    print(value)

for key, value in website.items():
    print(f"{key}: {value}")

# Task 6 - Nested Dictionaries

projects = {
    "project1": {
        "name": "WordPress Website",
        "budget": 5000,
        "status": "Active",
    },
    "project2": {
        "name": "WooCommerce Store",
        "budget": 8000,
        "status": "In Progress"
    }
}

print(projects["project1"]["name"])
print(projects["project2"]["status"])
projects["project1"]["status"] = "Completed"
projects["project3"] = {
    "name": "Membership Website",
    "budget": 6000,
    "status": "Planning"
}
for key,value in projects.items():
    print(f"Name: {value["name"]}")
    print(f"Status: {value["status"]}")

# Task 7 - Print projects with status completed

for value in projects.values():
    if value["status"] == "Completed":
        print(value["name"])