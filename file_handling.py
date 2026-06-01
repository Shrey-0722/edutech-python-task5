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


        