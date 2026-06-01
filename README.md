**Edutech Solution Python Development Internship**

# Task 5 — File Handling & Automation Tools

## File Structure

Python_Task5/

├── file_handling.py     
├── automation.py         
├── data.txt              
├── data.csv              
├── data.json            
├── screenshots/          
│   ├── file_handling.png
│   └── automation.png
└── README.md             

## Descriptions

### 1. `file_handling.py` 
| Section             | Operation | Description                                                 |
|---------------------|-----------|-------------------------------------------------------------|
| **Text — Read**     | `r`       | Opens `data.txt` and prints its contents                    |
| **Text — Write**    | `w`       | Overwrites `data.txt` with `"Hello World"`                  |
| **Text — Append**   | `a`       | Appends `"New Record Added"` to the file                    |
| **Error Handling**  | `try/except` | Reads `data.csv` inside a `try` block; handles `FileNotFoundError` |
| **CSV — Write**     | `csv.writer` | Creates `data.csv` with a header row and four student records |
| **JSON — Write**    | `json.dump`  | Serializes a Python dictionary to `data.json` with indentation |

#### Code
```python
# Reading files
with open("data.txt", "r") as file:
    content = file.read()
    print(content)
    print()
    
# Writing files
with open("data.txt", "w")as file:
    file.write("Hello World")
    
# Appending data to files
with open("data.txt", "a") as file:
    file.write("\nNew Record Added")
    
# Handling Errors
try:
    with open("data.csv", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")
    
# Handling CSV files
import csv

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    
    writer.writerow(["Name", "Age", "Grade"])
    writer.writerow(["Shrey", 20, "A"])
    writer.writerow(["Darsh", 20, "B"])
    writer.writerow(["Shruu", 20, "A"])
    writer.writerow(["Jinal", 20, "A"])
    
    print("CSV file created successfully")
    print()
 
# Handling JSON files
import json

data = {
    "name": "Shrey",    
    "age": 20,
    "grade": "A"
}
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)
    
print("JSON file created successfully")
```

#### Output
```
Hello World
New Record Added

Name,Age,Grade
Shrey,20,A
Darsh,20,B
Shruu,20,A
Jinal,20,A

CSV file created successfully

JSON file created successfully
```

---

### 2. `automation.py` — Student Record Management System

An interactive CLI application that automates student record management using CSV as the data store.

#### Features

| Option | Action                  | Description                                           |
|--------|-------------------------|-------------------------------------------------------|
| `1`    | Add Student Record      | Prompts for name, age, and grade; appends to `data.csv` |
| `2`    | View Student Records    | Reads and displays all rows from `data.csv`           |
| `3`    | Exit                    | Terminates the program                                |

#### Code
```python
import csv

while True:
    print("\n ----Student Record Management System----")
    print("1. Add Student Record")
    print("2. View Student Records")
    print("3. Exit")
    
    choice = input("Enter your choice:")
    
    if choice == "1":
        name = input("Enter student name:")
        age = input("Enter student age:")
        grade = input("Enter student grade:")
        
        with open("data.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, age, grade])
            
        print("Student record added successfully")
        
    elif choice == "2":
        try:
            with open("data.csv", "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    print(row)
        except FileNotFoundError:
            print("No student records found")
            
    elif choice == "3":
        print("Exiting the program...")
        break
    else:
        print("Invalid choice. Please try again.")
```

#### Output

```
 ----Student Record Management System----
1. Add Student Record
2. View Student Records
3. Exit
Enter your choice: 1
Enter student name: Om
Enter student age: 20
Enter student grade: A
Student record added successfully

 ----Student Record Management System----
1. Add Student Record
2. View Student Records
3. Exit
Enter your choice: 2
['Name', 'Age', 'Grade']
['Shrey', '20', 'A']
['Darsh', '20', 'B']
['Shruu', '20', 'A']
['Jinal', '20', 'A']
['Om', '20', 'A']

 ----Student Record Management System----
1. Add Student Record
2. View Student Records
3. Exit
Enter your choice: 3
Exiting the program...
```

---

## Data Files

### `data.txt`
```
Hello World
New Record Added
```

### `data.csv`
```
Name,Age,Grade
Shrey,20,A
Darsh,20,B
Shruu,20,A
Jinal,20,A
Om,20,A
```

### `data.json`
```json
{
    "name": "Shrey",
    "age": 20,
    "grade": "A"
}
```

---

## Screenshots

### File Handling Output
![file_handling output](screenshots/file_handling.png)

### Automation Tool Output
![automation output](screenshots/automation.png)

---


## Interview Questions

### Q1. Why do we need external data storage in Python?
External data storage allows programs to **persist data beyond runtime**. Without it, all variables and data are lost when the program ends. Files (`.txt`, `.csv`, `.json`) let us save, retrieve, and share data across sessions and between different applications.

### Q2. What are the common file formats used for external data storage?

| Format | Best  | Python Module |
|--------|----------|---------------|
| `.txt` | Simple text, logs, notes | Built-in `open()` |
| `.csv` | Tabular/structured data (rows & columns) | `csv` |
| `.json` | Nested/hierarchical data, API communication | `json` |

### Q3. How do you handle file path errors in Python?
Using `try/except` blocks to catch `FileNotFoundError`:
```python
try:
    with open("data.csv", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")
```
This prevents the program from crashing when a file doesn't exist.

### Q4. How do you append data dynamically to a file?
Use the `"a"` (append) mode to add new data without overwriting existing content:
```python
with open("data.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, age, grade])
```
This is used in `automation.py` to add student records dynamically based on user input.

### Q5. What is the difference between `json.dump()` and `json.dumps()`?
- `json.dump(data, file)` — writes JSON directly to a **file object**
- `json.dumps(data)` — returns JSON as a **string** (useful for printing or sending over network)

---

## Deliverables

### 1. What is the difference between `'w'` and `'a'` file modes?

| Aspect            | `'w'` (Write Mode)                          | `'a'` (Append Mode)                          |
|-------------------|----------------------------------------------|-----------------------------------------------|
| **Behavior**      | Overwrites the entire file contents          | Adds new content to the end of the file       |
| **Existing Data** | Deletes all previous data                  | Preserves all previous data                 |
| **File Pointer**  | Positioned at the beginning of the file  | Positioned at the end of the file         |
| **If File Missing**| Creates a new file                          | Creates a new file                            |
| **Use Case**      | Resetting or regenerating a file from scratch | Logging, adding records incrementally         |

**Example from this project:**
```python
# 'w' mode — overwrites data.txt with fresh content
with open("data.txt", "w") as file:
    file.write("Hello World")

# 'a' mode — adds a new line without removing "Hello World"
with open("data.txt", "a") as file:
    file.write("\nNew Record Added")
```


### 2. What is the purpose of the `with` statement in file handling?
The `with` statement is a context manager that automatically handles resource cleanup. When used with file operations, it guarantees that the file is properly closed after the block executes — even if an exception occurs.

**Without `with` (manual approach):**
```python
file = open("data.txt", "r")
content = file.read()
file.close()  # Must remember to close — easy to forget!
```

**With `with` (recommended):**
```python
with open("data.txt", "r") as file:
    content = file.read()
# File is automatically closed here — no risk of resource leaks
```

## Created By
Shrey Gamit
