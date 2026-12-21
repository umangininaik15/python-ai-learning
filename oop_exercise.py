
# Lesson 8 - OOP Exercise

class Developer:

    def __init__(self, name, role, experience):
        # Store the three values as object attributes
        self.name = name
        self.role = role
        self.experience = experience

    def display_details(self):
        # Display the developer's name, role and experience
        print(f"Name: {self.name}")        
        print(f"Role: {self.role}")        
        print(f"Experience: {self.experience}")        


# Create two Developer objects
developer1 = Developer("Umangini", "WordPress Developer", 10)

developer2 = Developer("John", "Python Developer", 5)


# Display both developers' details
developer1.display_details()

print("-------------------")

developer2.display_details()
