
# Example 1: if and else

age = 25

if age >= 18:
    print("You are eligible to register.")
else:
    print("You are not eligible to register.")


# Example 2: if, elif and else

marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


# Example 3: Logical operators

age = 25
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")


# Example 4: For loop

for number in range(1, 6):
    print(number)


# Example 5: While loop

count = 1

while count <= 5:
    print(count)
    count = count + 1
