# PLP – File Handling and Exception Handling in Python

This repository contains Python programs demonstrating basic **file handling** and **exception handling** concepts.  
The programs show how to read from and write to files, and how to handle errors gracefully using `try`, `except`, and other exception mechanisms.

## Example 1: File Handling

```python
# Writing to a file
with open("example.txt", "w") as file:
    file.write("Hello, this is a test file.\n")
    file.write("This file demonstrates file handling in Python.\n")

# Reading from the file
with open("example.txt", "r") as file:
    content = file.read()
    print("File Content:\n", content)
