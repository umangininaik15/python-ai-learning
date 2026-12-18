# Print all numbers from 1 to 20.
for i in range(1, 21):
    print(i)

# Print all even numbers from 1 to 20.
n=2
while n<=20 :
    print(n)
    n=n+2

# Display Multiplication Table of any number.
num = int(input("Enter number"))
for j in range(1, 11):
    print(f"{num} x {j} =  {num*j}")

# Calculate the sum of all numbers from 1 up to an input number

num = int(input("Enter number"))
total = 0
i=1
while i<=num :
    total = total+i
    i+=1

print(f"{total}")

# Number guessing game

secret_number = 7
guess = int(input("Guess the number"))

while(guess != secret_number):
    
    if(guess > secret_number): 
        print("Too high")
    
    else:
        print("Too low")
    
    guess = int(input("Guess the number"))
    
print("Congratulations! You guessed it.")