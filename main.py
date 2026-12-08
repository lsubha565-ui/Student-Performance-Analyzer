
import json
import csv
import os


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

FILE_NAME = "students.json"

REPORT_FOLDER = "reports"

SUBJECTS = ["Python", "Java", "SQL", "Maths", "English"]


# ==========================================
# FILE HANDLING
# ==========================================

def load_students():

    if os.path.exists(FILE_NAME):

        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

                if not isinstance(data, list):
                    print("Invalid student data format.")
                    return []

                return data

        except (json.JSONDecodeError, OSError):
            print("Unable to load student records.")
            return []

    return []


def save_students(students):

    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# ==========================================
# STUDENT CLASS
# ==========================================

class Student:

    def __init__(self, student_id, name, age, marks):

        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    # Calculate total marks
    def calculate_total(self):

        return sum(self.marks.values())

    # Calculate average marks
    def calculate_average(self):

        return self.calculate_total() / len(self.marks)

    # Calculate grade
    def calculate_grade(self):

        average = self.calculate_average()

        if average >= 90:
            return "A+"

        elif average >= 80:
            return "A"

        elif average >= 70:
            return "B"

        elif average >= 60:
            return "C"

        elif average >= 50:
            return "D"

        else:
            return "F"

    # Check pass or fail
    def get_status(self):

        if all(mark >= 35 for mark in self.marks.values()):
            return "Pass"

        return "Fail"

    # Display student details
    def display(self):

        print("\n----------------------------------")

        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)

        for subject, mark in self.marks.items():
            print(subject, ":", mark)

        print("Total:", self.calculate_total())

        print(
            "Average:",
            round(self.calculate_average(), 2)
        )

        print("Grade:", self.calculate_grade())

        print("Status:", self.get_status())

        print("----------------------------------")


# ==========================================
# PERFORMANCE ANALYZER CLASS
# ==========================================

class PerformanceAnalyzer:

    def __init__(self):

        self.students = load_students()

    # Convert dictionary into Student objects
    def get_student_objects(self):

        return [

            Student(
                s["student_id"],
                s["name"],
                s["age"],
                s["marks"]
            )

            for s in self.students
        ]

    # ======================================
    # ADD STUDENT
    # ======================================

    def add_student(self):

        student_id = input("Enter Student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty.")
            return

        if any(
            s["student_id"] == student_id
            for s in self.students
        ):

            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        try:

            age = int(input("Enter Age: "))

            if age <= 0:
                print("Age must be positive.")
                return

            marks = {}

            for subject in SUBJECTS:

                mark = float(
                    input(f"Enter {subject} Marks: ")
                )

                if not 0 <= mark <= 100:

                    print("Marks must be between 0 and 100.")
                    return

                marks[subject] = mark

            student = {

                "student_id": student_id,
                "name": name,
                "age": age,
                "marks": marks
            }

            self.students.append(student)

            save_students(self.students)

            print("\nStudent added successfully!")

        except ValueError:

            print("Please enter valid numeric values.")

    # ======================================
    # VIEW ALL STUDENTS
    # ======================================

    def view_students(self):

        if not self.students:

            print("No student records found.")
            return

        for student in self.get_student_objects():

            student.display()

    # ======================================
    # SEARCH STUDENT
    # ======================================

    def search_student(self):

        student_id = input(
            "Enter Student ID to search: "
        ).strip()

        for student in self.get_student_objects():

            if student.student_id == student_id:

                student.display()
                return

        print("Student not found!")

    # ======================================
    # UPDATE STUDENT
    # ======================================

    def update_student(self):

        student_id = input(
            "Enter Student ID to update: "
        ).strip()

        for student in self.students:

            if student["student_id"] == student_id:

                print("\n1. Update Name")
                print("2. Update Age")
                print("3. Update Subject Marks")

                choice = input("Enter choice: ").strip()

                if choice == "1":

                    new_name = input(
                        "Enter new name: "
                    ).strip()

                    if new_name:

                        student["name"] = new_name

                        print("Name updated successfully!")

                    else:

                        print("Name cannot be empty.")
                        return

                elif choice == "2":

                    try:

                        new_age = int(
                            input("Enter new age: ")
                        )

                        if new_age <= 0:

                            print("Age must be positive.")
                            return

                        student["age"] = new_age

                        print("Age updated successfully!")

                    except ValueError:

                        print("Enter a valid age.")
                        return

                elif choice == "3":

                    print("\nAvailable Subjects:")

                    for subject in SUBJECTS:
                        print(subject)

                    subject = input(
                        "Enter subject name: "
                    ).strip()

                    if subject not in student["marks"]:

                        print("Invalid subject!")
                        return

                    try:

                        new_mark = float(
                            input("Enter new mark: ")
                        )

                        if not 0 <= new_mark <= 100:

                            print("Marks must be between 0 and 100.")
                            return

                        student["marks"][subject] = new_mark

                        print("Marks updated successfully!")

                    except ValueError:

                        print("Enter a valid mark.")
                        return

                else:

                    print("Invalid choice!")
                    return

                save_students(self.students)
                return

        print("Student not found!")

    # ======================================
    # DELETE STUDENT
    # ======================================

    def delete_student(self):

        student_id = input(
            "Enter Student ID to delete: "
        ).strip()

        for student in self.students:

            if student["student_id"] == student_id:

                confirm = input(
                    "Are you sure? (yes/no): "
                ).strip().lower()

                if confirm == "yes":

                    self.students.remove(student)

                    save_students(self.students)

                    print("Student deleted successfully!")

                else:

                    print("Deletion cancelled.")

                return

        print("Student not found!")

    # ======================================
    # FIND CLASS TOPPER
    # ======================================

    def find_topper(self):

        students = self.get_student_objects()

        if not students:

            print("No student records found.")
            return

        topper = max(
            students,
            key=lambda s: s.calculate_average()
        )

        print("\nCLASS TOPPER")

        topper.display()

    # ======================================
    # PASSED STUDENTS
    # ======================================

    def passed_students(self):

        students = self.get_student_objects()

        passed = list(
            filter(
                lambda s: s.get_status() == "Pass",
                students
            )
        )

        if not passed:

            print("No students passed.")
            return

        print("\nPASSED STUDENTS")

        for student in passed:

            print(
                student.name,
                "- Average:",
                round(student.calculate_average(), 2)
            )

    # ======================================
    # FAILED STUDENTS
    # ======================================

    def failed_students(self):

        students = self.get_student_objects()

        failed = list(
            filter(
                lambda s: s.get_status() == "Fail",
                students
            )
        )

        if not failed:

            print("No students failed.")
            return

        print("\nFAILED STUDENTS")

        for student in failed:

            print(
                student.name,
                "- Average:",
                round(student.calculate_average(), 2)
            )

    # ======================================
    # STUDENT RANKING
    # ======================================

    def sort_students(self):

        students = self.get_student_objects()

        if not students:

            print("No student records found.")
            return

        sorted_students = sorted(

            students,

            key=lambda s: s.calculate_average(),

            reverse=True
        )

        print("\nSTUDENT RANKING")

        for rank, student in enumerate(
            sorted_students,
            start=1
        ):

            print(

                rank,

                student.name,

                "- Average:",

                round(student.calculate_average(), 2),

                "- Grade:",

                student.calculate_grade()
            )

    # ======================================
    # SUBJECT-WISE ANALYSIS
    # ======================================

    def subject_analysis(self):

        students = self.get_student_objects()

        if not students:

            print("No student records found.")
            return

        print("\nSUBJECT-WISE CLASS AVERAGE")

        for subject in SUBJECTS:

            marks = list(

                map(
                    lambda s: s.marks[subject],
                    students
                )
            )

            average = sum(marks) / len(marks)

            print(
                subject,
                ":",
                round(average, 2)
            )

    # ======================================
    # CSV REPORT EXPORT
    # ======================================

    def export_csv(self):

        students = self.get_student_objects()

        if not students:

            print("No student records available!")
            return

        os.makedirs(
            REPORT_FOLDER,
            exist_ok=True
        )

        file_path = os.path.join(
            REPORT_FOLDER,
            "student_performance.csv"
        )

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([

                "Student ID",
                "Name",
                "Age",
                "Python",
                "Java",
                "SQL",
                "Maths",
                "English",
                "Total",
                "Average",
                "Grade",
                "Status"

            ])

            for student in students:

                writer.writerow([

                    student.student_id,
                    student.name,
                    student.age,

                    *[
                        student.marks[subject]
                        for subject in SUBJECTS
                    ],

                    student.calculate_total(),

                    round(
                        student.calculate_average(),
                        2
                    ),

                    student.calculate_grade(),

                    student.get_status()

                ])

        print("\nCSV report exported successfully!")

        print("File location:", file_path)


# ==========================================
# MAIN APPLICATION
# ==========================================

def main():

    analyzer = PerformanceAnalyzer()

    while True:

        print("\n========================================")
        print("       STUDENT PERFORMANCE ANALYZER")
        print("========================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Find Class Topper")
        print("7. View Passed Students")
        print("8. View Failed Students")
        print("9. Student Ranking")
        print("10. Subject-wise Analysis")
        print("11. Export CSV Report")
        print("12. Exit")

        choice = input(
            "\nEnter your choice: "
        ).strip()

        try:

            match choice:

                case "1":
                    analyzer.add_student()

                case "2":
                    analyzer.view_students()

                case "3":
                    analyzer.search_student()

                case "4":
                    analyzer.update_student()

                case "5":
                    analyzer.delete_student()

                case "6":
                    analyzer.find_topper()

                case "7":
                    analyzer.passed_students()

                case "8":
                    analyzer.failed_students()

                case "9":
                    analyzer.sort_students()

                case "10":
                    analyzer.subject_analysis()

                case "11":
                    analyzer.export_csv()

                case "12":

                    print(
                        "\nThank you for using Student Performance Analyzer!"
                    )

                    break

                case _:

                    print("Invalid choice! Please try again.")

        except (ValueError, KeyError, TypeError) as error:

            print("Application error:", error)


# ==========================================
# PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":

    main()
