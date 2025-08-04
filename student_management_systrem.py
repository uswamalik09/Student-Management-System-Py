import random
import matplotlib.pyplot as plt

# ------------------ Global Data ------------------ #
students = {}
teachers = {}
admins = {"admin": {"password": "admin123"}}
courses = {
    "CS101": {"title": "Intro to Programming", "max_seats": 3, "enrolled": []},
    "MTH101": {"title": "Calculus I", "max_seats": 3, "enrolled": []},
}
salary_slips = {}
system_logs = []

# ------------------ Base User Class ------------------ #
class User:
    def __init__(self, username, password):
        self._username = username
        self._password = password

    def check_password(self, password):
        return self._password == password

    def change_password(self, new_password):
        self._password = new_password
        print("Password changed successfully.")

# ------------------ Student Class ------------------ #
class Student(User):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.courses = []
        self.cgpa_record = {}

    def enroll_course(self, course_code):
        if course_code in courses:
            if len(courses[course_code]["enrolled"]) < courses[course_code]["max_seats"]:
                if self._username not in courses[course_code]["enrolled"]:
                    courses[course_code]["enrolled"].append(self._username)
                    self.courses.append(course_code)
                    print(f"Enrolled in {course_code}")
                else:
                    print("Already enrolled.")
            else:
                print("Section full.")
        else:
            print("Invalid course code.")

    def unenroll_course(self, course_code):
        if course_code in self.courses:
            self.courses.remove(course_code)
            courses[course_code]["enrolled"].remove(self._username)
            print(f"Unenrolled from {course_code}")
        else:
            print("Not enrolled in this course.")

    def view_cgpa(self):
        print("\nAcademic Record:")
        for sem, cgpa in self.cgpa_record.items():
            print(f"{sem}: {cgpa}")
        if self.cgpa_record:
            self.plot_cgpa()

    def plot_cgpa(self):
        semesters = list(self.cgpa_record.keys())
        values = list(self.cgpa_record.values())
        plt.plot(semesters, values, marker='o')
        plt.title("CGPA Trend")
        plt.xlabel("Semester")
        plt.ylabel("CGPA")
        plt.ylim(0, 4.0)
        plt.grid()
        plt.show()

    def view_teachers(self):
        print("\nTeacher Profiles:")
        for t in teachers.values():
            print(f"Name: {t.name}, Qualification: {t.qualification}, Contact: {t.contact}")

# ------------------ Teacher Class ------------------ #
class Teacher(User):
    def __init__(self, username, password, name="", qualification="", contact=""):
        super().__init__(username, password)
        self.name = name
        self.qualification = qualification
        self.contact = contact

    def update_info(self, name, qualification, contact):
        self.name = name
        self.qualification = qualification
        self.contact = contact
        print("Information updated.")

    def clear_info(self):
        self.name = ""
        self.qualification = ""
        self.contact = ""
        print("Personal information deleted.")

    def view_info(self):
        print("\n--- Teacher Profile ---")
        print(f"Name: {self.name or 'N/A'}")
        print(f"Qualification: {self.qualification or 'N/A'}")
        print(f"Contact: {self.contact or 'N/A'}")

    def view_salary_slips(self):
        slips = salary_slips.get(self._username, [])
        if slips:
            print("\nSalary Slips:")
            for slip in slips:
                print(f"• {slip}")
        else:
            print("No salary slips available.")

# ------------------ Admin Class ------------------ #
class Admin(User):
    def __init__(self, username, password):
        super().__init__(username, password)

    def view_all(self):
        print("\n-- All Students --")
        for uname, stu in students.items():
            print(f"{uname}: Enrolled in {stu.courses}")
        print("\n-- All Teachers --")
        for uname, t in teachers.items():
            print(f"{uname}: {t.name}, {t.qualification}")

    def create_student(self):
        uname = f"stu{len(students)+1}"
        pwd = f"pass{random.randint(1000,9999)}"
        students[uname] = Student(uname, pwd)
        print(f"Student Created → Username: {uname}, Password: {pwd}")
        system_logs.append(f"[Admin] Created student {uname}")

    def create_teacher(self):
        uname = f"teach{len(teachers)+1}"
        pwd = f"pass{random.randint(1000,9999)}"
        name = input("Name: ")
        qual = input("Qualification: ")
        contact = input("Contact: ")
        teachers[uname] = Teacher(uname, pwd, name, qual, contact)
        print(f"Teacher Created → Username: {uname}, Password: {pwd}")
        system_logs.append(f"[Admin] Created teacher {uname}")

    def remove_user(self, role):
        uname = input("Enter username to remove: ")
        if role == "student" and uname in students:
            del students[uname]
            print("Student removed.")
        elif role == "teacher" and uname in teachers:
            del teachers[uname]
            print("Teacher removed.")
        else:
            print("User not found.")
        system_logs.append(f"[Admin] Removed {role} {uname}")

    def view_logs(self):
        print("\n-- System Logs --")
        for log in system_logs:
            print(log)

# ------------------ Menus ------------------ #
def student_menu(std):
    while True:
        print("\n--- Student Menu ---")
        print("1. Enroll Course")
        print("2. Unenroll Course")
        print("3. View CGPA Record")
        print("4. View Teacher Profiles")
        print("5. Change Password")
        print("6. Logout")
        choice = input("Choose: ")

        if choice == "1":
            code = input("Enter course code: ").upper()
            std.enroll_course(code)
        elif choice == "2":
            code = input("Enter course code: ").upper()
            std.unenroll_course(code)
        elif choice == "3":
            std.view_cgpa()
        elif choice == "4":
            std.view_teachers()
        elif choice == "5":
            new_pass = input("New password: ")
            std.change_password(new_pass)
        elif choice == "6":
            break

def teacher_menu(tch):
    while True:
        print("\n--- Teacher Menu ---")
        print("1. View Salary Slips")
        print("2. View Personal Info")
        print("3. Update Personal Info")
        print("4. Delete Personal Info")
        print("5. Change Password")
        print("6. Logout")
        choice = input("Choose: ")

        if choice == "1":
            tch.view_salary_slips()
        elif choice == "2":
            tch.view_info()
        elif choice == "3":
            name = input("Name: ")
            qual = input("Qualification: ")
            contact = input("Contact: ")
            tch.update_info(name, qual, contact)
        elif choice == "4":
            confirm = input("Are you sure you want to delete your personal info? (yes/no): ").lower()
            if confirm == "yes":
                tch.clear_info()
        elif choice == "5":
            new_pass = input("New password: ")
            tch.change_password(new_pass)
        elif choice == "6":
            break

def admin_menu(admin):
    while True:
        print("\n1. View All Users\n2. Create Student\n3. Create Teacher\n4. Remove Student\n5. Remove Teacher\n6. View Logs\n7. Logout")
        choice = input("Select: ")
        if choice == '1':
            admin.view_all()
        elif choice == '2':
            admin.create_student()
        elif choice == '3':
            admin.create_teacher()
        elif choice == '4':
            admin.remove_user("student")
        elif choice == '5':
            admin.remove_user("teacher")
        elif choice == '6':
            admin.view_logs()
        else:
            break

# ------------------ Login ------------------ #
def login():
    print("\nWelcome to the Portal System")
    username = input("Username: ")
    password = input("Password: ")

    if username in admins and admins[username]["password"] == password:
        admin_menu(Admin(username, password))
    elif username in students and students[username].check_password(password):
        student_menu(students[username])
    elif username in teachers and teachers[username].check_password(password):
        teacher_menu(teachers[username])
    else:
        print("Invalid credentials.")

# -------- Add Sample Teachers -------- #
for i in range(1, 16):
    uname = f"teacher{i}"
    pwd = f"pass{i}"
    name = f"Teacher {i}"
    qual = f"MS Subject{i}"
    contact = f"03001234{str(100 + i)}"
    teachers[uname] = Teacher(uname, pwd, name, qual, contact)
    salary_slips[uname] = [f"July 2025 - PKR {80000 + i * 500}"]

# -------- Add Sample Students -------- #
for i in range(1, 16):
    uname = f"student{i}"
    pwd = f"pass{i}"
    students[uname] = Student(uname, pwd)
    students[uname].cgpa_record = {
        "Sem1": round(random.uniform(2.5, 3.8), 2),
        "Sem2": round(random.uniform(2.5, 3.8), 2)
    }

# ------------------ Main ------------------ #
while True:
    login()
    again = input("\nLogin again? (y/n): ")
    if again.lower() != 'y':
        break
