# Exercise 2: GUI Programming with Tkinter
import tkinter as tk
from tkinter import messagebox, ttk
from final_project.sub_student import Student, encode_data, decode_data

class StudentManagementGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System 2665 - Dashboard")
        self.root.geometry("500x400")

        # Dashboard Title
        ttk.Label(root, text="Student Management System", font=("Arial", 16, "bold")).pack(pady=20)

        # Main Navigation Buttons
        ttk.Button(root, text="1. Add New Student", width=25, command=self.open_add_window).pack(pady=5)
        ttk.Button(root, text="2. View Student Details", width=25, command=self.open_view_window).pack(pady=5)
        ttk.Button(root, text="3. Update Student Record", width=25, command=self.open_update_window).pack(pady=5)
        ttk.Button(root, text="4. Delete Student Record", width=25, command=self.open_delete_window).pack(pady=5)

    # ADD RECORD WINDOW
    def open_add_window(self):
        # ACS Ethcial Compliance: PRIVACY CONSENT
        # Access to data entry only if consent is 'Yes'
        # Demonstrates ACS Code of Ethics: Informed Consent.
        consent = messagebox.askquestion("Privacy Consent", 
            "Do you consent to the collection and storage of your data like name, age and marks "
            "in accordance with privacy regulations?")
        
        if consent != 'yes':
            messagebox.showwarning("Access Denied", "Consent is required to add a record.")
            return

        add_win = tk.Toplevel(self.root)
        add_win.title("Add New Student - 2665")
        
        ttk.Label(add_win, text="Name:").grid(row=0, column=0, padx=10, pady=5)
        input_name = ttk.Entry(add_win)
        input_name.grid(row=0, column=1, padx=10, pady=5)

        ttk.Label(add_win, text="Age:").grid(row=1, column=0, padx=10, pady=5)
        input_age = ttk.Entry(add_win)
        input_age.grid(row=1, column=1, padx=10, pady=5)

        ttk.Label(add_win, text="Marks (e.g. 80, 90):").grid(row=2, column=0, padx=10, pady=5)
        input_marks = ttk.Entry(add_win)
        input_marks.grid(row=2, column=1, padx=10, pady=5)

        def submit_add():
            if consent != 'yes':
                return
            
            # Capture Data only if consent is given
            name = input_name.get()
            age_str = input_age.get()
            marks = input_marks.get()

            # Validate Name (No numbers allowed, Spaces allowed)
            if not name.replace(" ", "").isalpha():
                messagebox.showerror("Invalid Input", "Name must only contain letters.")
                return

            # Validate Age (Must be a number and within range)
            if not age_str.isdigit():
                messagebox.showerror("Invalid Input", "Age must be a number.")
                return
            age = int(age_str)
            if int(age) < 5 or int(age) > 60:
                messagebox.showerror("Invalid Input", "Age must be between 5 and 60.")
                return

            try:
                # Parsing Markss
                marks_list = [float(m.strip()) for m in marks.split(',')]
                for m in marks_list:
                    if m < 0 or m > 100:
                        messagebox.showerror("Invalid Marks")

                # Encrypt the strings and then store in database
                enc_name = encode_data(name)
                enc_age = encode_data(age)

                # Pass the encrypted versions to your class
                stu = Student(enc_name, enc_age, "Pending")

                # In Task 4, this calls finalize_enrollment()
                success, stu_id, grade = stu.finalize_enrollment(name, age, marks_list, consent)
                if success:
                    messagebox.showinfo("Success", f"Student {name} saved successfully.\n"
                                f"Assigned Id is {stu_id}\n"
                                f"Calculated Grade is {grade}")
                    add_win.destroy()

                else:
                    messagebox.showerror("Error", "Failed to save record.")

            except ValueError:
                messagebox.showerror("Error", "Marks must be numbers separated by commas!")

        ttk.Button(add_win, text="Save Record", command=submit_add).grid(row=3, columnspan=2, pady=10)

    # VIEW RECORD WINDOW
    def open_view_window(self):
        view_win = tk.Toplevel(self.root)
        view_win.title("View Student Record - 2665")

        ttk.Label(view_win, text="Enter Student ID:").pack(pady=5)
        id_search = ttk.Entry(view_win)
        id_search.pack(pady=5)

        def fetch():
            # In Task 4, this calls db.read_student()
            if not id_search.get().strip().isdigit():
                messagebox.showerror("Invalid Input", f"Student ID must be digits only")
                return
            
            try:
                result = Student.fetch_student(id_search.get().strip())
                if result:
                    id, name, age, grade = result
                    dec_name = decode_data(name)
                    dec_age = decode_data(age)
                    dec_grade = decode_data(grade)
                    messagebox.showinfo("Database Result", f"ID: {id}\nName: {dec_name}\nAge: {dec_age}\nGrade: {dec_grade}")

                else:
                    messagebox.showerror("Not Found", f"No record exists for Student ID: {id_search.get()}")

            except Exception as e:
                messagebox.showerror("System Error", f"An error occurred: {e}")

        ttk.Button(view_win, text="Search", command=fetch).pack(pady=10)

    # UPDATE RECORD WINDOW
    def open_update_window(self):
        upd_win = tk.Toplevel(self.root)
        upd_win.title("Update Student Record - 2665")
        # Search by ID
        ttk.Label(upd_win, text="SEARCH WITH ID", font=('Arial', 10, 'bold')).grid(row=0, column=0, columnspan=2, pady=10)

        ttk.Label(upd_win, text="Student ID:").grid(row=1, column=0, sticky="e", padx=5)
        id_search = ttk.Entry(upd_win)
        id_search.grid(row=1, column=1, sticky="w", padx=5)

        # Edit Fields
        ttk.Label(upd_win, text="MODIFY DETAILS", font=('Arial', 10, 'bold')).grid(row=3, column=0, columnspan=2, pady=20)

        ttk.Label(upd_win, text="Update Name:").grid(row=4, column=0, sticky="e", padx=5, pady=5)
        name_upd = ttk.Entry(upd_win)
        name_upd.grid(row=4, column=1, sticky="w", padx=5)

        ttk.Label(upd_win, text="Update Age:").grid(row=5, column=0, sticky="e", padx=5, pady=5)
        age_upd = ttk.Entry(upd_win)
        age_upd.grid(row=5, column=1, sticky="w", padx=5)

        ttk.Label(upd_win, text="Update Marks: (Leave blank if no change)").grid(row=6, column=0, sticky="e", padx=5, pady=5)
        marks_upd = ttk.Entry(upd_win)
        marks_upd.grid(row=6, column=1, sticky="w", padx=5)

        # Functions for Button
        def handle_fetch():
            nonlocal commit_btn, name_upd, age_upd, marks_upd # Tells that these attributes are in parent method
            stu_id = id_search.get()
            if not stu_id:
                messagebox.showwarning("Input Required", "Please enter an ID first.")
                return
            result = Student.fetch_student(stu_id)
            if result:
                # Clears fields first
                name_upd.delete(0, tk.END)
                age_upd.delete(0, tk.END)
                marks_upd.delete(0, tk.END)

                # Fill with current data
                name_upd.insert(0, decode_data(result[1]))
                age_upd.insert(0, decode_data(result[2]))

                # Enabling Commit Changes Button now
                commit_btn.config(state = "normal")

            else:
                messagebox.showerror("Error", "ID not found.")
        
        def handle_submit_update():
            # Capture Data
            stu_id = id_search.get().strip()
            name = name_upd.get().strip()
            age = age_upd.get().strip()
            marks = marks_upd.get().strip()
            stu = Student(name, age, "Pending")

            # Security Validation
            if not stu_id or not name or not age:
                messagebox.showerror("Validation Error", "Student ID, Name and Age fields must be filled to update.")
                return
            
            # 3. Parsing Marks
            try:
                if marks == "":
                    # If no new marks entered then fetch existing marks
                    current_record = Student.fetch_student(stu_id)
                    final_grade = current_record[3] # Index 3 has current grade
            
                else:
                    marks_list = [float(m.strip()) for m in marks.split(',')]
                    # In Task 4, this calls calculate_grade() method
                    final_grade = stu.calculate_grade(marks_list)

                # Encrypt the strings
                enc_name = encode_data(name)
                enc_age = encode_data(age)
                enc_grade = encode_data(str(final_grade))
                
                # Ethical Confirmation
                confirm = messagebox.askyesno("Confirm Update", "Are you sure you want to overwrite this record?")
                if confirm:
                    stu.db.update_student(stu_id, enc_name, enc_age, enc_grade)
                    messagebox.showinfo("Success", "Record updated successfully.\n"
                                        f"ID: {stu_id}\nName: {name}\nAge: {age}\nGrade: {final_grade}")
                    upd_win.destroy()

            except Exception as e:
                messagebox.showerror("Update Error", f"Could not update: {e}")


        # Action Buttons
        ttk.Button(upd_win, text="Fetch Record", command=handle_fetch, width=15).grid(row=2, column=1, sticky="e", padx=5, pady=5)

        commit_btn = tk.Button(upd_win, text="Commit Changes", state = "disabled", command=handle_submit_update, 
                  bg="green", fg="white", width=20)
        commit_btn.grid(row=7, column=0, columnspan=2, pady=20)

    # DELETE RECORD WINDOW
    def open_delete_window(self):
        del_win = tk.Toplevel(self.root)
        del_win.title("Delete Student Record - 2665")

        ttk.Label(del_win, text="Enter ID to DELETE:").pack(pady=5)
        id = ttk.Entry(del_win)
        id.pack(pady=5)

        def confirm_delete():
            # Preventing accidental data loss
            if messagebox.askyesno("WARNING", f"Permanent Action: Delete Student Record for ID {id.get().strip()}?"):
                stu = Student("","","") # To access DB , Create Student instance
                if stu.delete_student(id.get().strip()):
                    messagebox.showinfo("Deleted", f"Record with Student ID {id.get().strip()} is removed.")
                    del_win.destroy()
                else:
                    messagebox.showerror("Error", f"Student ID {id.get().strip()} not found in database.")

        tk.Button(del_win, text="Permanently Delete", bg="red", fg="white", 
                  command=confirm_delete).pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementGUI(root)
    root.mainloop()
    
