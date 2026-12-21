
# Lesson 8 - OOP Exercise

class Developer:

    def __init__(self, name, role, experience, skills):
        # Store the three values as object attributes
        self.name = name
        self.role = role
        self.experience = experience
        self.skills = skills

    def display_details(self):
        # Display the developer's name, role and experience
        print(f"Name: {self.name}")        
        print(f"Role: {self.role}")        
        print(f"Experience: {self.experience} years")  

    def update_experience(self, new_experience):
        self.experience = new_experience

    def display_skills(self):
        print(f"Skills:")
        for skill in self.skills:
            print(f"- {skill}")


# Create two Developer objects
developer1 = Developer("Umangini", "WordPress Developer", 10, ["Leadership", "PHP", "Javascript"])

developer2 = Developer("John", "Python Developer", 5, ["Javascript"])


# Display both developers' details
developer1.display_details()

print("-------------------")

developer2.display_details()

print("-------------------")

developer1.update_experience(11)
developer1.display_details()
developer1.display_skills()