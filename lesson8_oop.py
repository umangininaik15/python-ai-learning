
# Lesson 8 - Object-Oriented Programming

# Creating a class
class Website:

    # Constructor
    def __init__(self, name, url, platform):
        self.name = name
        self.url = url
        self.platform = platform

    # Method
    def display_details(self):
        print(f"Website Name: {self.name}")
        print(f"Website URL: {self.url}")
        print(f"Platform: {self.platform}")


# Creating objects
company_website = Website(
    "CoderKube",
    "https://example.com",
    "WordPress"
)

client_website = Website(
    "Client Portfolio",
    "https://client.com",
    "Webflow"
)


# Calling methods
company_website.display_details()

print("-------------------")

client_website.display_details()



# Modifying object attributes

class Developer:

    def __init__(self, name, role, experience):
        self.name = name
        self.role = role
        self.experience = experience

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Role: {self.role}")
        print(f"Experience: {self.experience} years")

    def update_role(self, new_role):
        self.role = new_role
        print(f"Role updated to: {self.role}")


developer = Developer("Umangini", "WordPress Developer", 10)

developer.display_details()

print("-------------------")

# Update the role
developer.update_role("Python Developer")

print("-------------------")

# Display updated details
developer.display_details()



# Lesson 8 - Inheritance

# Parent class
class Developer:

    def __init__(self, name, experience):
        self.name = name
        self.experience = experience

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Experience: {self.experience} years")


# Child class 1
class WordPressDeveloper(Developer):

    def wordpress_skills(self):
        print("Skills: WordPress, PHP, WooCommerce")


# Child class 2
class PythonDeveloper(Developer):

    def python_skills(self):
        print("Skills: Python, Django, FastAPI")


# Create objects
developer1 = WordPressDeveloper("Umangini", 11)

developer2 = PythonDeveloper("John", 5)


# Use inherited methods
developer1.display_details()
developer1.wordpress_skills()

print("-------------------")

developer2.display_details()
developer2.python_skills()


# Method Overriding

class Employee:

    def __init__(self, name, company):
        self.name = name
        self.company = company

    def display_role(self):
        print("Role: Employee")


class TeamLeader(Employee):

    def display_role(self):
        print("Role: Team Leader")


class Developer(Employee):

    def display_role(self):
        print("Role: Software Developer")


# Create objects
employee = Employee("John", "CoderKube")
leader = TeamLeader("Umangini", "CoderKube")
developer = Developer("David", "CoderKube")


# Call the same method on different objects
employee.display_role()
leader.display_role()
developer.display_role()



# Encapsulation

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def display_details(self):
        print(f"Employee: {self.name}")
        print(f"Salary: {self.__salary}")

    def update_salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary
            print("Salary updated successfully!")
        else:
            print("Invalid salary!")


employee = Employee("Umangini", 50000)

employee.display_details()

# Update salary using a method
employee.update_salary(60000)

employee.display_details()



# Lesson 8 - Polymorphism

class WordPressDeveloper:

    def develop(self):
        print("Developing WordPress websites")


class PythonDeveloper:

    def develop(self):
        print("Developing Python applications and APIs")


class ReactDeveloper:

    def develop(self):
        print("Developing React user interfaces")


# Create objects
wordpress = WordPressDeveloper()
python = PythonDeveloper()
react = ReactDeveloper()


# Call the same method on different objects
wordpress.develop()
python.develop()
react.develop()
