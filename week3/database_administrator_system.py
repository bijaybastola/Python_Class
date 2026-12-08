#Database administrstor system with database(sqlite3)

import sqlite3

#Database connection
connection = sqlite3.connect("students.db")
cursor = connection.cursor()

#create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    address TEXT,
    age INTEGER
)
""")
connection.commit()

#Add students
def add_student():
    name = input("Enter student name: ")
    address = input("Enter address: ")
    age = int(input("Enter age: "))

    cursor.execute(
        "INSERT INTO students (name, address, age) VALUES (?, ?, ?)",
        (name, address, age)
    )
    connection.commit()
    print("Student added successfully!\n")

#Update students
def update_student():
    student_id = int(input("Enter student ID to update: "))
    address = input("Enter new address: ")
    age = int(input("Enter new age: "))

    cursor.execute(
        "UPDATE students SET address = ?, age = ? WHERE id = ?",
        (address, age, student_id)
    )
    connection.commit()

    if cursor.rowcount == 0:
        print("Student not found.\n")
    else:
        print("Student updated successfully!\n")

#Delete student
def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    connection.commit()

    if cursor.rowcount == 0:
        print("Student not found.\n")
    else:
        print("Student deleted successfully!\n")

#Search student
def search_student():
    name = input("Enter student name: ")

    cursor.execute(
        "SELECT * FROM students WHERE name = ?",
        (name,)
    )

    students = cursor.fetchall()

    if students:
        print("\nSearch Results")
        for student in students:
            print(f"ID      : {student[0]}")
            print(f"Name    : {student[1]}")
            print(f"Address : {student[2]}")
            print(f"Age     : {student[3]}")
    else:
        print("No student found.\n")
# Main Menu
while True:
    print("\n===== Database administrstor system =====")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Delete Student")
    print("4. Search Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        update_student()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        search_student()

    elif choice == "5":
        print("Closing program...")
        connection.close()
        break

    else:
        print("Invalid choice! Please try again.")
connection.close()