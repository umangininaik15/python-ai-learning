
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
