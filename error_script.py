print("--- Simple Calculator ---")

try:
    # 1. Try to convert the input to a number
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    
    # 2. If successful, perform the calculation
    result = num1 + num2
    print(f"The sum is: {result}")

except ValueError:
    # 3. If conversion fails (user typed a letter), run this block
    print("ERROR: Invalid input! Please enter only whole numbers (integers).")

print("Program finished.")
