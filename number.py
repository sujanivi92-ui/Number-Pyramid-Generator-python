
# Number Pyramid Generator

while True:
    rows = int(input("Enter the number of rows (negative number to stop): "))

    # Stop if user enters a negative number
    if rows < 0:
        print("Program stopped.")
        break

    # Generate pyramid pattern
    for i in range(1, rows + 1):
        # Print spaces
        print(" " * (rows - i), end="")
        # Print numbers
        for j in range(1, i + 1):
            print(j, end=" ")
        print()  # Move to the next line
