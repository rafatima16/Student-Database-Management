# Exercise 1: Database operations with Python.

import sqlite3

class StudentDatabase:
    
    def __init__(self):
        self.conn = sqlite3.connect('student_records_2665.db')
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        # Creates the Students table and Student_Grades Table with unique parameter 2665
        # Separates basic info from sensitive grade data for better privacy.
        # Inclusion of privacy_consent field for GDPR/APP compliance
          
        # Table 1: General Student Information
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS Students_2665 (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            privacy_consent TEXT CHECK (privacy_consent = 'Yes')
            )''')
            
        # Table 2: Sensitive Academic Records & Consent
        # Ensures only 'Yes' consent allows data storage
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS Student_Grades_2665 (
            grade_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            grade TEXT,
            FOREIGN KEY (student_id) REFERENCES Students_2665 (student_id)
        )''')

        self.conn.commit()
        print("Tables 'Students_2665' and 'Student_Grades_2665' initialized successfully.")

    def create_student(self, name, age, grade, privacy_consent):
        # INSERT: Adds a new student record securely
        # Privacy Check: Do not store data if consent is not granted (GDPR requirement)
        if privacy_consent.strip().capitalize() != "Yes":
            print(f"Data Entry Blocked: User did not give a Privacy consent 'Yes'.")
            return False
        
        '''BCS Professional Standard: Using parameterized queries (?) 
            to ensure data security and prevent SQL injection attacks'''
        try:
            # Insert into Table 1
            self.cursor.execute("INSERT INTO Students_2665 (name, age) VALUES (?, ?)", (name, age))
            stu_id = self.cursor.lastrowid

            # Insert into Table 2 (The sensitive data)
            self.cursor.execute("INSERT INTO Student_Grades_2665 (student_id, grade) VALUES (?, ?)", (stu_id, grade))
            self.conn.commit()
            return stu_id
        
        except sqlite3.Error as e:
            print(f"Database Security Error: {e}")
            return False

    def read_student(self, stu_id):
        # SELECT: Retrieves a student record.
        # Performs a JOIN operation to retrieve all details of student.
        query = ('''
            SELECT S.student_id, S.name, S.age, G.grade
            FROM Students_2665 S
            JOIN Student_Grades_2665 G ON S.student_id = G.student_id 
            WHERE S.student_id = ?
        ''')
        return self.cursor.execute(query, (stu_id,)).fetchone()

    def update_student(self, stu_id, name, age, grade):
        # UPDATE: Modifies an existing record using parameterized queries for security.
        self.cursor.execute("UPDATE Students_2665 SET name = ?, age = ? WHERE student_id = ?", (name, age, stu_id))
        self.cursor.execute("UPDATE Student_Grades_2665 SET grade = ? WHERE student_id = ?", (grade, stu_id))
        self.conn.commit()
        return f"Details Updated:\nID: {stu_id}\nName: {name}\nAge: {age}\nGrade: {grade}"

    def delete_student(self, stu_id):
        # DELETE: Removes a record from the database (Right to be deleted)
        try:
            # Delete from Student_Grades_2665 first (Foreign Key constraint)
            self.cursor.execute("DELETE FROM Student_Grades_2665 WHERE student_id = ?", (stu_id,))
            # Delete main information from Students_2665
            self.cursor.execute("DELETE FROM Students_2665 WHERE student_id = ?", (stu_id,))
            self.conn.commit()
            if self.cursor.rowcount > 0:
                return True
            else:
                return False

        except sqlite3.Error as e:
            print(f"Delete Error: {e}")

    def __del__(self):
        # Closes the connection to maintain database integrity.
        self.conn.close()

if __name__ == "__main__":
    db = StudentDatabase()
    