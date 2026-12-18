# WordPress Project Manager
# 1. Create a list containing 4 project names
# 2. Print all projects
# 3. Add a fifth project
# 4. Remove one project
# 5. Print the total number of projects
# 6. Display each project using a for loop

projects = ["WordPress Website", "WooCommerce Store", "Elementor Portfolio", "Membership Website"]

print("Projects")
print(projects)

projects.append("Business Website")
print(projects)

projects.pop(4)
print(projects)

length = len(projects)
print(length)

for project in projects:
    print(project)


# Find a project
# 1. Ask the user to enter a project name.
# 2. Check whether that project exists in the projects list.
# 3. If it exists, print "Project found!".
# 4. Otherwise, print "Project not found!".

project_name = input("Enter a project name: ")
if(project_name in projects):
    print("Project Found")
else:
    print("Project not found")

# Case Insensitive

project_name = input("Enter a project name: ").lower()
if project_name in [project.lower() for project in projects]:
    print("Project Found")
else:
    print("Project not found")
