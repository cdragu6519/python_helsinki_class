try:
    # Code that might raise an error
    numerator = int(input("Enter a numerator: "))
    denominator = int(input("Enter a denominator: "))
    result = numerator / denominator
    print(f"The result is: {result}")
except ValueError:
    print("Invalid input: Please enter a valid integer.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
else:
    print("Division successful!")
finally:
    print("Execution of the try-except block is complete.")
