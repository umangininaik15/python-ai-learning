
# Python Lesson 6 - Tuples and Sets

# 1. Creating a tuple
developers = ("John", "David", "Sarah")
print(developers)

# 2. Accessing tuple elements
print(developers[0])
print(developers[-1])

# 3. Tuple methods
numbers = (10, 20, 10, 30, 10)
print(numbers.count(10))
print(numbers.index(20))

# 4. Looping through a tuple
technologies = ("WordPress", "React", "Python", "Shopify")

for technology in technologies:
    print(technology)

# 5. Creating a set
skills = {"PHP", "JavaScript", "WordPress", "PHP", "Python"}
print(skills)

# 6. Adding and removing set elements
skills.add("React")
skills.remove("PHP")
skills.discard("JavaScript")
print(skills)

# 7. Set operations
developer1 = {"PHP", "WordPress", "JavaScript"}
developer2 = {"Python", "JavaScript", "React"}

print("Union:", developer1 | developer2)
print("Intersection:", developer1 & developer2)
print("Difference:", developer1 - developer2)
