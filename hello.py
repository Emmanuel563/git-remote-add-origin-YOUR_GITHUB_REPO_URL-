# Function Definition
def count_up():
    """This function asks for a limit and counts up to it."""
    # Initialize a counter variable
    counter = 1

    # Ask the user how high to count
    limit = int(input("How high should I count? "))

    # Start the loop
    while counter <= limit:
        print("Count:", counter)
        counter = counter + 1

    print("Loop finished!")


# Main part of the script: Call the function
print("Starting the counting program...")
count_up()

