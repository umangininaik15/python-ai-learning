# Creating a list

developers = ["Umangini", "John", "David", "Sarah"]

# Display entire list
print(developers)

# Access individual elements
print(developers[0])
print(developers[1])

# Display last element
print(developers[-1])

# Add a new developer
developers.append("Michael")

print(developers)


# Important list methods

# append()	- Add an item
# insert()	- Add an item at a specific position
# remove()	- Remove an item by value
# pop()	- Remove an item by index (last by default)
# sort() - Sort the list
# reverse() - Reverse the list
# len() - Get the number of items

# Updating list elements

projects = ["WordPress Website", "WooCommerce Store", "Portfolio Website"]

print(projects)

# Update the second project
projects[1] = "Online Shopping Website"

print(projects)

# Nested Lists

teams = [
    ["John", "David", "Sarah"],
    ["Umangini", "Michael", "Alex"]
]

print(teams)
print(teams[0])
print(teams[1])
print(teams[0][0])
print(teams[0][1])
print(teams[1][0])

# List Comprehensions
# new_list = [expression for item in existing_list]

numbers = [1, 2, 3, 4, 5]

squares = [number * number for number in numbers]

print(squares)