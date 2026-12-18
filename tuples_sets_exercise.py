# Task 1 – Tuple

technologies = ("WordPress","React","Python","Shopify")

# Print the first technology
print(technologies[0])

# Print the last technology
print(technologies[-1])

# Print the total number of technologies
print(len(technologies))

# Print each technology
for technology in technologies:
    print(technology)

# Task 2 - Tuple Methods

numbers = (10, 20, 30, 20, 40, 20, 50)
print(numbers.count(20))
print(numbers.index(40))

# Task 3 – Set

technologies = {"PHP", "Javascript", "WordPress", "PHP", "Python", "Javascript"}

# Print the set
print(technologies)

# Add React
technologies.add("React")

# Remove PHP
technologies.remove("PHP")

# Print the updated set
print(technologies)

# Task 4 – Set operations

developer1 = {"PHP", "WordPress", "JavaScript", "WooCommerce"}
developer2 = {"Python", "JavaScript", "React", "WooCommerce"}

# All unique skills using union.
print(developer1 | developer2)

# Common skills using intersection.
print(developer1 & developer2)

# Skills only in developer1 using difference.
print(developer1 - developer2)