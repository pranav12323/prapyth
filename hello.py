# Square root without using sqrt() function

num = float(input("Enter a number: "))

# Initial guess
guess = num / 2

# Loop to find square root
for i in range(10):
    guess = (guess + num / guess) / 2

print("Square root is:", guess)