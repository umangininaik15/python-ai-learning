
# Employment Management System

class Employee:

    def __init__(self, name, role, experience, salary):
        self.name = name
        self.role = role
        self.experience = experience

        # Initialize salary with validation
        self.__salary = 0
        self.update_salary(salary, show_message=False)

    def display_details(self):
        print("Employee Details")
        print("----------------")
        print(f"Name: {self.name}")
        print(f"Role: {self.role}")
        print(f"Experience: {self.experience} years")

    def display_salary(self):
        print(f"Salary: {self.__salary}")

    def update_salary(self, new_salary, show_message=True):
        if new_salary > 0:
            self.__salary = new_salary

            if show_message:
                print("Salary updated successfully.")
        else:
            print("Salary must be above 0")

    def display_role(self):
        print("General Employee")

class TeamLeader(Employee):

    def __init__(self, name, role, experience, salary, team_size):
        super().__init__(name, role, experience, salary)
        self.team_size = team_size

    def display_team(self):
        print(f"Team Size: {self.team_size}")

    def display_role(self):
        print("Team Leader")

class Developer(Employee):

    def __init__(self, name, role, experience, salary, programming_language):
        super().__init__(name, role, experience, salary)
        self.programming_language = programming_language

    def display_role(self):
        print("Software Developer")

    def display_language(self):
        print(f"Language: {self.programming_language}")

def show_employee_role(employee):
    employee.display_role()
    
# Create employee objects

employee1 = Employee("Rahul", "WordPress Developer", 5, 50000)
employee2 = Employee("Priya", "Frontend Developer", 3, 70000)

# Create TeamLeader object

team_leader = TeamLeader("Rahul","Team Leader",8,90000, 6)

# Create Developer object

developer = Developer("Umangini", "Senior Developer", 10, 60000, "Python")

# Display employee details

employee1.display_details()
employee1.display_salary()

print()

employee2.display_details()
employee2.display_salary()

print()

team_leader.display_details()
team_leader.display_salary()
team_leader.display_team()

# Test Salary Updates

print("\n--- Salary Update Tests ---")

employee1.update_salary(60000)
employee1.display_salary()

employee1.update_salary(-5000)
employee1.display_salary()

show_employee_role(employee1)
show_employee_role(employee2)
show_employee_role(team_leader)
show_employee_role(developer)

developer.display_language()