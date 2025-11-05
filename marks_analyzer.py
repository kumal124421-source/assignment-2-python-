# ==========================================
# Student Marks Analyzer
# Author: Diya Kumal
# Date: 5 November 2025
# Experiment Title: Building a Student Marks Analyzer
# ==========================================

import csv
def display_menu():
    print("\n===== Student Marks Analyzer =====")
    print("1. Enter student marks manually")
    print("2. Read marks from CSV file")
    print("3. Display analysis result")
    print("4. Export results to CSV")
    print("5. Exit")
    print("===========================================")

# Function to input data manually
def input_manual():
    students = {}
    n = int(input("Enter number of students: "))
    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        marks = float(input(f"Enter marks for {name}: "))
        students[name] = marks
    return students

# Function to read data from CSV file
def read_csv():
    students = {}
    filename = input("Enter CSV filename (with .csv extension): ")
    try:
        with open(filename, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # skip header if present
            for row in reader:
                if len(row) >= 2:
                    students[row[0]] = float(row[1])
        print("Data imported successfully!")
    except FileNotFoundError:
        print("❌ File not found. Please check the name and try again.")
    return students

# Function to assign grade
def assign_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'F'

# Function to analyze data
def analyze_data(students):
    if not students:
        print("⚠ No data available to analyze.")
        return

    grades = {}
    for name, marks in students.items():
        grades[name] = assign_grade(marks)

    top_score = max(students.values())
    average = sum(students.values()) / len(students)
    pass_students = [name for name, marks in students.items() if marks >= 40]
    fail_students = [name for name, marks in students.items() if marks < 40]

    print("\n========= Result Summary =========")
    print(f"Top Score: {top_score}")
    print(f"Average Score: {average:.2f}")
    print(f"Total Students: {len(students)}")
    print(f"Passed: {len(pass_students)} | Failed: {len(fail_students)}")
    print("==================================")

    print("\nName\t\tMarks\tGrade")
    print("----------------------------------")
    for name, marks in students.items():
        print(f"{name:<15}{marks:<10}{grades[name]}")
    print("----------------------------------")

    print("\n✅ Passed Students:", ", ".join(pass_students))
    print("❌ Failed Students:", ", ".join(fail_students))

    return grades

# Function to export results to CSV
def export_results(students, grades):
    if not students:
        print("⚠ No data to export.")
        return
    filename = "results.csv"
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Marks", "Grade"])
        for name, marks in students.items():
            writer.writerow([name, marks, grades[name]])
    print(f"✅ Results exported successfully to {filename}!")

# Main program loop
def main():
    students = {}
    grades = {}

    while True:
        display_menu()
        choice = input("Enter your choice (1–5): ")

        if choice == '1':
            students = input_manual()
        elif choice == '2':
            students = read_csv()
        elif choice == '3':
            grades = analyze_data(students)
        elif choice == '4':
            if not grades:
                print("⚠ Please analyze data first before exporting.")
            else:
                export_results(students, grades)
        elif choice == '5':
            print("👋 Exiting program. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

# Run the program
if __name__ == "_main_":
    main()