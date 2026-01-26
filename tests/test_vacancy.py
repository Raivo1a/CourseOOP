import unittest

from src.vacancy import Vacancy


class TestVacancy(unittest.TestCase):

    def setUp(self):
        self.vacancy_1 = Vacancy(
            "Python разработчик", "http://python.com", 40000, 100000, "Требуется python разработчик"
        )
        self.vacancy_2 = Vacancy("Java разработчик", "http://java.com", 20000, 40000)
        self.vacancy_3 = Vacancy("Тестировщик", "http://tester.com", 40000, 90000)

    def test_initialization(self):
        self.assertEqual(self.vacancy_1.title, "Python разработчик")
        self.assertEqual(self.vacancy_1.url, "http://python.com")
        self.assertEqual(self.vacancy_1.salary_from, 40000)
        self.assertEqual(self.vacancy_1.salary_to, 100000)
        self.assertEqual(self.vacancy_1.description, "Требуется python разработчик")

    def test_comparisons(self):
        self.assertTrue(self.vacancy_1 > self.vacancy_2)
        self.assertTrue(self.vacancy_2 < self.vacancy_1)
        self.assertTrue(self.vacancy_1 == self.vacancy_3)
        self.assertFalse(self.vacancy_1 == self.vacancy_2)
