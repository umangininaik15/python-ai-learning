# Task 1 - Update Projects

projects = ["WordPress Website", "WooCommerce Store", "Portfolio Website"]

# Change "WooCommerce Store" to "Membership Website"
projects[1] = "Membership Website"

# Print updated list
print(projects)

# Task 2 - Nested Lists

teams = [
    ["John", "David", "Sarah"],
    ["Michael", "Alex", "Robert"]
]

# Print David
print(teams[0][1])

# Print Alex
print(teams[1][1])

# Add "Umangini" to the second team
teams[1].append("Umangini")

# Print updated teams
print(teams)

# Task 3 – List comprehension

numbers = [2, 4, 6, 8, 10]
doubled_numbers = [number*2 for number in numbers]

print(doubled_numbers)