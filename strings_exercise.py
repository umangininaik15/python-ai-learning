
# Lesson 7 - Strings Exercise

developer_name = "Umangini"
technology = "WordPress Development"
company = "CoderKube Technologies"

# Task 1: Print the length of each string
print(len(developer_name))
print(len(technology))
print(len(company))

# Task 2: Print the first character of technology
print(technology[0])

# Task 3: Print the last character of technology
print(technology[-1])

# Task 4: Extract the word WordPress from technology
print(technology[:9])

# Task 5: Print the company name in reverse
print(company[::-1])

# Task 6: Print the first 9 characters of company
print(company[:9])

# Convert developer_name to uppercase.
print(developer_name.upper())

# Convert technology to lowercase.
print(technology.lower())

# Replace "WordPress" with "Python" in technology.
print(technology.replace("WordPress","Python"))

# Remove extra spaces from "   Learning Python   ".
string = "  Learning Python  "
print(string.strip())

# Check whether "Technologies" exists in company.
print("Technologies" in company)



# Task 1: Split this string into a list of technologies.
skills = "PHP, JavaScript, Python, React"
skills = skills.split(", ")
print(f"Split list: {skills}")

# Task 2: Join this list into one string separated by " | ".
frameworks = ["React", "Django", "FastAPI"]
print(" | ".join(frameworks))

# Task 3: Check whether the filename starts with "report".
filename = "report_2026.pdf"
print(filename.startswith("report"))

# Task 4: Check whether the filename ends with ".pdf".
print(filename.endswith(".pdf"))

# Task 5: Check whether this value contains only digits.
phone = "9876543210"
print(phone.isdigit())

# Task 6: Check whether this name contains only alphabetic characters.
name = "Umangini"
print(name.isalpha())