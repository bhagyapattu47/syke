import math

number = 5  # Replace with any non-negative integer

if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    result = math.factorial(number)
    print(f"The factorial of {number} is {result}")

# Output for number = 5: The factorial of 5 is 120
