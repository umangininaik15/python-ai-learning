
# Lesson 8 - Inheritance Exercise

# Parent class
class Employee:

    def __init__(self, name, company):
        self.name = name
        self.company = company

    def display_details(self):
        print(f"Employee: {self.name}")
        print(f"Company: {self.company}")

    def display_role(self):
        print("Role: Employee")


# Child class
class TeamLeader(Employee):

    def __init__(self, name, company, team_size):
        # Initialize the parent class attributes here
        super().__init__(name, company)
        self.team_size = team_size

    def display_team(self):
        # Display the team size
        print(f"Team Size: {self.team_size}")

    def display_role(self):
        print("Role: Team Leader")


# Create an object
leader = TeamLeader("Umangini", "CoderKube Technologies", 8)

# Call parent method
leader.display_details()

# Call child method
leader.display_team()

# Call override function
leader.display_role()