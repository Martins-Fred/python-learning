# Build an application that manages student records, calculates grades, stores information in a database and retrieves results.

# To build an application that manages student records, calculates grades, stores information in a database, and retrieves results, we can use Python along with SQLite for the database management. 
# Below is a simple implementation of such an application.

import sqlite3

# sqlite3 is a lightweight database that comes built-in with Python, making it easy to set up and use for small applications. This code creates a simple student database application that allows you to add students, retrieve individual student records, retrieve all student records, and calculate the average grade of all students.

class StudentDatabase:
    def __init__(self, db_name='students.db'):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        with self.conn:
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    grade REAL NOT NULL
                )
            ''')

    def add_student(self, name, grade):
        with self.conn:
            self.conn.execute('INSERT INTO students (name, grade) VALUES (?, ?)', (name, grade))

    def get_student(self, student_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
        return cursor.fetchone()

    def get_all_students(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM students')
        return cursor.fetchall()

    def calculate_average_grade(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT AVG(grade) FROM students')
        return cursor.fetchone()[0]

    def close(self):
        self.conn.close()

# Example usage
if __name__ == '__main__':
    db = StudentDatabase()

    # Adding students
    db.add_student('Alice', 85.5)
    db.add_student('Bob', 92.0)
    db.add_student('Charlie', 78.0)

    # Retrieving a student by ID
    student = db.get_student(1)
    print(f'Student ID: {student[0]}, Name: {student[1]}, Grade: {student[2]}')

    # Retrieving all students
    all_students = db.get_all_students()
    print('All Students:')
    for s in all_students:
        print(f'ID: {s[0]}, Name: {s[1]}, Grade: {s[2]}')

    # Calculating average grade
    average_grade = db.calculate_average_grade()
    print(f'Average Grade: {average_grade}')

    db.close()

