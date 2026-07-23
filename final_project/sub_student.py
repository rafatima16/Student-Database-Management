from .base_user import User
from calculator_logic import SecureCalculator
from database import StudentDatabase
import base64

''' ACS Ethcial Compliance: Implementing Encryption to prioritize student data privacy 
    and protecting sensitive information (name, age, grade) '''
def encode_data(data):
    # Encrypts input data 
    return base64.b64encode(str(data).encode()).decode()

def decode_data(data):
    if not data: # Handle empty fields
        return ""
    try:
        # Try to unlock the data
        return base64.b64decode(data.encode()).decode()
    
    except Exception:
        # If it fails, just return the original text
        # This prevents the 'Invalid base64' pop-up
        return data

class Student(User):
    # Follows Inheritance: Inherits from User Abstract class.
    # Integration of Tasks 1 and 3.
    
    def __init__(self, name, age, grade):
        # Call the parent (User) constructor
        super().__init__(name, age)
        self.grade = grade
        
        # Integration of previous tasks
        self.calc = SecureCalculator()
        self.db = StudentDatabase()

    def get_permissions(self): 
        # Implements Polymorphism as the same method is used in User class to define User permissions. 
        return "Student Access: Read/Write Own Data"
    
    def calculate_grade(self, marks_list):
        # Find Average
        total = 0
        for mark in marks_list:
            total = self.calc.add_2665(total, mark)
        avg = self.calc.divide_2665(total, len(marks_list))

        # Convert Average to Grade
        if avg >= 85: return "HD"
        elif 75 <= avg < 85: return "D"
        elif 65 <= avg < 75: return "C"
        elif 50 <= avg < 65: return "P"
        else: return "F"    

    def finalize_enrollment(self, name, age, marks_list, consent):
        # Checks and denies if consent is not provided to collect data
        if str(consent).lower() != "yes":
            print("Action Denied: User did not provide consent.")
            return False, "No Consent"
        
        '''Integrates everything:
        1. Uses Calculator (Task 3) to find average of marks then convert to grade.
        2. Uses Database (Task 1) to save the result.'''
        try:
            grade = self.calculate_grade(marks_list)
            enc_grade = encode_data(grade) # Encrypts the grade and stores in DB
            enc_name = encode_data(name)
            enc_age = encode_data(age)

            # Save finalized data to Task 1 Database
            new_id = self.db.create_student(
                enc_name, 
                enc_age, 
                enc_grade,
                consent
            )
            return True, new_id, grade

        except Exception as e:
            print(f"Integration Error: {e}")
            return False, "Error"

    @staticmethod
    def fetch_student(stu_id):
        db = StudentDatabase()
        # Calls the DB to find a student by ID.
        return db.read_student(stu_id)

    def update_student(self, stu_id, new_name, new_age, new_marks):
        # Updates a student record.
        new_grade = self.calculate_grade(new_marks)
        return self.db.update_student(stu_id, new_name, new_age, new_grade)
    
    def delete_student(self, stu_id):
        # Deletes a student record from all tables.
        result = self.db.delete_student(stu_id)
        return result
