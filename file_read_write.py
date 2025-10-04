
# File Read & Write Challenge

# Read from the original file and write a modified version
try:
    # Open the original file
    with open("input.txt", "r") as infile:
        content = infile.readlines()
    
    # Modify content (for example, add line numbers)
    modified_content = [f"Line {i+1}: {line}" for i, line in enumerate(content)]
    
    # Write to a new file
    with open("output.txt", "w") as outfile:
        outfile.writelines(modified_content)
    
    print("File has been read and modified successfully. Check 'output.txt'.")
except FileNotFoundError:
    print("Error: 'input.txt' does not exist!")
except Exception as e:
    print("An unexpected error occurred:", e)
