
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
