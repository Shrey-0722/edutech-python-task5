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