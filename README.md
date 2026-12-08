# 🎓 Student Performance Analyzer

A Python-based application designed to manage student academic records and analyze their academic performance. It calculates total marks, averages, grades, pass/fail status, and generates performance reports.

## 📌 Project Overview

The **Student Performance Analyzer** is a command-line application developed using Python and Object-Oriented Programming (OOP).

It helps users maintain student records, evaluate academic performance, identify top-performing students, and generate subject-wise performance reports.

Student records are stored in JSON format, and performance reports can be exported as CSV files.

## ✨ Features

- **Add Student:** Add student details and subject marks.
- **View Students:** Display all registered student records.
- **Search Student:** Find a student using their ID.
- **Update Student:** Modify existing student information and marks.
- **Delete Student:** Remove student records.
- **Total Marks:** Calculate the total marks obtained.
- **Average Marks:** Calculate the average score.
- **Grade Calculation:** Automatically assign grades based on average marks.
- **Pass/Fail Analysis:** Determine student results based on subject marks.
- **Topper Identification:** Find the highest-performing student.
- **Performance Ranking:** Display students according to their performance.
- **Subject-wise Analysis:** Calculate average marks for each subject.
- **CSV Report Generation:** Export student performance reports.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OOP | Code organization and reusability |
| JSON | Student data storage |
| CSV | Performance report generation |
| Unittest | Unit testing |

## 📚 Subjects

The application analyzes marks in the following subjects:

- Python
- Java
- SQL
- Mathematics
- English

## 📊 Grading System

| Average Marks | Grade |
|---|---|
| 90 – 100 | A+ |
| 80 – 89 | A |
| 70 – 79 | B |
| 60 – 69 | C |
| 50 – 59 | D |
| Below 50 | F |

**Pass Criteria:** A student must score at least 35 marks in every subject to pass.

## 📁 Project Structure

```text
Student_Performance_Analyzer/
│
├── main.py
├── test_student.py
├── .gitignore
├── README.md
│
├── students.json
│
└── reports/
    └── student_performance.csv
```

*Note: `students.json` and generated CSV reports are created by the application when needed. They may not appear in the repository if excluded through `.gitignore`.*

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Student-Performance-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd Student-Performance-Analyzer
```
### 3. Run the Application

```bash
python main.py
```

### 4. Run Unit Tests

```bash
python -m unittest -v
```

## 💾 Data Storage

- Student records are stored in a JSON file.
- Performance reports are exported to CSV format.
- The application uses Python's built-in `json` and `csv` modules.

## 🧪 Testing

Unit tests are implemented using Python's built-in `unittest` framework to verify:

- Total marks calculation
- Average marks calculation
- Grade calculation
- Pass result
- Fail result

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and problem-solving
- Object-Oriented Programming concepts
- File handling using JSON
- CSV report generation
- Exception handling
- Writing unit tests
- Organizing a Python project into reusable components

## 👩‍💻 Author

**MCA Student**

Developed as a Python learning and portfolio project.

---

⭐ If you find this project useful, feel free to explore the source code and share your feedback.
