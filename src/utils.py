from src.api_hh import HeadHunterAPI
from src.file_manager import JSONFileManager
from src.vacancy import Vacancy


def get_vacancies(search: str, area: str, num_pages: int = 1):
    """Получает вакансии и возвращает список объектов Vacancy"""
    hh_api = HeadHunterAPI()
    vacancies = []
    for page in range(num_pages):
        data = hh_api.get_vacancies(search, area, page)
        if not data or "items" not in data:
            continue
        for item in data["items"]:
            vacancy = create_vacancy(item)
            if vacancy:
                vacancies.append(vacancy)
    return vacancies


def create_vacancy(item: dict):
    """Создает объект Vacancy из элемента, полученного от API"""
    try:
        salary_from = item["salary"]["from"] if item["salary"] and item["salary"]["from"] else 0
        salary_to = item["salary"]["to"] if item["salary"] and item["salary"]["to"] else 0
    except (TypeError, KeyError):
        salary_from = 0
        salary_to = 0

    try:
        description = item["snippet"]["requirement"] or item["snippet"]["responsibility"] or ""
    except (TypeError, KeyError):
        description = ""

    try:
        vacancy = Vacancy(
            title=item["name"],
            url=item["url"],
            salary_from=salary_from,
            salary_to=salary_to,
            description=description,
        )
        return vacancy
    except KeyError:
        return None


def display_vacancies(vacancies: list):
    """Выводит информацию о вакансиях"""
    if not vacancies:
        print("Нет вакансий соответствующих поиску")
        return

    for vacancy in vacancies:
        print(f"Название: {vacancy.title}")
        print(f"Ссылка: {vacancy.url}")
        print(f"Зарплата: {vacancy.salary_from} - {vacancy.salary_to}")
        print(f"Описание: {vacancy.description}")
        print("-" * 20)


def save_vacancies(vacancies: list, filename: str):
    """Сохраняет список вакансий в JSON-файл"""
    file_manager = JSONFileManager(filename)
    for vacancy in vacancies:
        file_manager.add_vacancy(dict(vacancy))
    print(f"Сохранено {len(vacancies)} вакансий в {filename}")


def load_vacancies(filename: str):
    """Загружает список вакансий из JSON-файла и преобразует его в объекты Vacancy"""
    file_manager = JSONFileManager(filename)
    vacancy_data = file_manager.get_vacancies()
    vacancies = []
    for data in vacancy_data:
        vacancy = Vacancy(**data)
        vacancies.append(vacancy)
    return vacancies
