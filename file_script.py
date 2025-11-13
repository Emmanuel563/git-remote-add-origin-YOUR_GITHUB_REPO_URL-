# Open the file in 'read' mode ('r')
print("--- YOUR NOTES ---")

try:
    with open("notes.txt", "r") as file:
        # Loop through each line in the file
        for line in file:
            # Print the line, stripping any extra spaces/newlines
            print("-> " + line.strip())

except FileNotFoundError:
    print("No notes found yet! Run the saving script first.")

print("------------------")

