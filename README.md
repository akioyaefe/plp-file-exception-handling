# PLP Assignment – File Handling & Exception Handling

This repository contains Python programs for the **File Read & Write Challenge** and the **Error Handling Lab**.  
The programs demonstrate reading and writing files, modifying file content, and handling errors gracefully.

---

## 1️⃣ File Read & Write Challenge 🖋️

**File:** `file_read_write.py`  

**Description:**  
- Reads a file named `input.txt`.  
- Modifies the content (for example, adding line numbers).  
- Writes the modified content to a new file `output.txt`.  
- Handles errors if the original file does not exist or other exceptions occur.

**Code Example:**

```python
try:
    with open("input.txt", "r") as infile:
        content = infile.readlines()
    
    modified_content = [f"Line {i+1}: {line}" for i, line in enumerate(content)]
    
    with open("output.txt", "w") as outfile:
        outfile.writelines(modified_content)
    
    print("File has been read and modified successfully. Check 'output.txt'.")
except FileNotFoundError:
    print("Error: 'input.txt' does not exist!")
except Exception as e:
    print("An unexpected error occurred:", e)
