
# Lesson 7 - Python Strings

# 1. Creating strings
name = "Umangini"
role = 'Senior WordPress Developer'
message = """Welcome to Python learning!
We are learning strings today."""

print(name)
print(role)
print(message)


# 2. String length
technology = "WordPress"

print(len(technology))


# 3. Accessing individual characters (Indexing)
language = "Python"

print(language[0])   # P
print(language[1])   # y
print(language[5])   # n
print(language[-1])  # n
print(language[-2])  # o


# 4. Extracting part of a string (Slicing)
language = "Python"

print(language[0:3])  # Pyt
print(language[2:6])  # thon
print(language[:4])   # Pyth
print(language[2:])   # thon
print(language[::-1]) # nohtyP


# 5. String Methods

text = "hello python"

# Uppercase
print(text.upper())

# Lowercase
print(text.lower())

# Capitalize first character
print(text.capitalize())

# Title case
print(text.title())

# Replace text
print(text.replace("python", "AI"))

# Remove spaces from beginning and end
message = "   Hello Python   "
print(message.strip())

# Count occurrences
sentence = "Python is great. Python is powerful."
print(sentence.count("Python"))

# Find text
print(sentence.find("great"))

# Check whether text exists
print("Python" in sentence)
print("JavaScript" in sentence)



# 6. split() - Convert string into a list

skills = "WordPress, PHP, JavaScript, Python"

skill_list = skills.split(",")

print(skill_list)


# 7. join() - Convert list into a string

technologies = ["WordPress", "React", "Python"]

result = ", ".join(technologies)

print(result)


# 8. startswith() - Check beginning of string

website = "https://example.com"

print(website.startswith("https"))
print(website.startswith("http"))


# 9. endswith() - Check ending of string

filename = "portfolio.pdf"

print(filename.endswith(".pdf"))
print(filename.endswith(".jpg"))


# 10. isdigit() - Check whether string contains only digits

number = "12345"

print(number.isdigit())


# 11. isalpha() - Check whether string contains only letters

name = "Umangini"

print(name.isalpha())

