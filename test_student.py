
import unittest

from main import Student


class TestStudent(unittest.TestCase):

    def setUp(self):

        self.student = Student(
            "101",
            "Arun",
            20,
            {
                "Python": 90,
                "Java": 80,
                "SQL": 70,
                "Maths": 60,
                "English": 50
            }
        )

    def test_calculate_total(self):

        self.assertEqual(
            self.student.calculate_total(),
            350
        )

    def test_calculate_average(self):

        self.assertEqual(
            self.student.calculate_average(),
            70
        )

    def test_calculate_grade(self):

        self.assertEqual(
            self.student.calculate_grade(),
            "B"
        )

    def test_student_status(self):

        self.assertEqual(
            self.student.get_status(),
            "Pass"
        )

    def test_failed_student(self):

        student = Student(
            "102",
            "Kumar",
            21,
            {
                "Python": 90,
                "Java": 20,
                "SQL": 70,
                "Maths": 60,
                "English": 50
            }
        )

        self.assertEqual(
            student.get_status(),
            "Fail"
        )


if __name__ == "__main__":

    unittest.main()
