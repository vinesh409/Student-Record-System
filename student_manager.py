import sqlite3


DB_NAME = "students.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():
    with connect_db() as connection:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                course TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL
            )
            """
        )


def add_student():
    name = input("Enter student name: ").strip()
    course = input("Enter course: ").strip()
    email = input("Enter email: ").strip()
    phone = input("Enter phone: ").strip()

    if not name or not course or not email or not phone:
        print("All fields are required.")
        return

    try:
      with connect_db() as connection:
          cursor = connection.cursor()
          cursor.execute(
              "INSERT INTO students (name, course, email, phone) VALUES (?, ?, ?, ?)",
              (name, course, email, phone),
          )
      print("Student added successfully.")
    except sqlite3.IntegrityError:
      print("A student with this email already exists.")


def view_students():
    with connect_db() as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students ORDER BY id DESC")
        students = cursor.fetchall()

    if not students:
        print("No student records found.")
        return

    for student in students:
        print(f"ID: {student[0]} | Name: {student[1]} | Course: {student[2]} | Email: {student[3]} | Phone: {student[4]}")


def search_student():
    keyword = input("Enter name or email to search: ").strip()

    with connect_db() as connection:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT * FROM students WHERE name LIKE ? OR email LIKE ?",
            (f"%{keyword}%", f"%{keyword}%"),
        )
        students = cursor.fetchall()

    if not students:
        print("No matching record found.")
        return

    for student in students:
        print(f"ID: {student[0]} | Name: {student[1]} | Course: {student[2]} | Email: {student[3]} | Phone: {student[4]}")


def update_student():
    student_id = input("Enter student ID to update: ").strip()
    name = input("Enter new name: ").strip()
    course = input("Enter new course: ").strip()
    email = input("Enter new email: ").strip()
    phone = input("Enter new phone: ").strip()

    with connect_db() as connection:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE students
            SET name = ?, course = ?, email = ?, phone = ?
            WHERE id = ?
            """,
            (name, course, email, phone, student_id),
        )

    if cursor.rowcount == 0:
        print("Student ID not found.")
    else:
        print("Student updated successfully.")


def delete_student():
    student_id = input("Enter student ID to delete: ").strip()

    with connect_db() as connection:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))

    if cursor.rowcount == 0:
        print("Student ID not found.")
    else:
        print("Student deleted successfully.")


def show_menu():
    print("\nStudent Record Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def main():
    create_table()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
