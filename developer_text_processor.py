
# Lesson 7 - Developer Profile Text Processor

# Developer information
name = input("Enter developer name: ")
role = input("Enter your role: ")
skills = input("Enter your skills separated by commas: ")
filename = input("Enter your portfolio filename: ")

# Process developer name
name = name.strip().title()

# Process role
role = role.strip().title()

# Process skills
skill_list = skills.split(",")

# Clean individual skills
clean_skills = []

for skill in skill_list:
    clean_skills.append(skill.strip().title())

# Join skills
formatted_skills = " | ".join(clean_skills)

# Check portfolio file
is_pdf = filename.strip().lower().endswith(".pdf")

# Display profile
print("\n--- Developer Profile ---")
print(f"Name: {name}")
print(f"Role: {role}")
print(f"Skills: {formatted_skills}")
print(f"Number of Skills: {len(clean_skills)}")
print(f"PDF Portfolio: {is_pdf}")
