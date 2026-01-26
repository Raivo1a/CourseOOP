import abc
import json


class FileManager(abc.ABC):
    """Абстрактный класс для работы с файлами, содержащими информацию о вакансиях"""

    @abc.abstractmethod
    def get_vacancies(self):
        """Получает данные из файла"""
        pass

    @abc.abstractmethod
    def add_vacancy(self, vacancy):
        """Добавляет вакансию в файл"""
        pass

    @abc.abstractmethod
    def delete_vacancy(self, vacancy_id: str):
        """Удаляет информацию о вакансии из файла"""
        pass

    @abc.abstractmethod
    def clear_file(self):
        """Очищает файл"""
        pass


class JSONFileManager(FileManager):
    """Класс для сохранения информации о вакансиях в JSON-файл"""

    def __init__(self, filename: str = "vacancies.json"):
        self.__filename = filename

    @property
    def filename(self) -> str:
        return self.__filename

    def get_vacancies(self):
        """Получает данные из JSON-файла"""
        try:
            with open(self.__filename, "r", encoding="utf-8") as f:
                data: list = json.load(f)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []
        return data

    def add_vacancy(self, vacancy: dict):
        """Добавляет вакансию в JSON-файл, не допуская дублирования"""
        existing_vacancies = self.get_vacancies()
        if vacancy not in existing_vacancies:
            existing_vacancies.append(vacancy)
            with open(self.__filename, "w", encoding="utf-8") as f:
                json.dump(existing_vacancies, f, indent=4, ensure_ascii=False)

    def delete_vacancy(self, vacancy_id: str):
        """Удаляет информацию о вакансии из JSON-файла"""
        vacancies = self.get_vacancies()
        updated_vacancies = [v for v in vacancies if v.get("url") != vacancy_id]
        with open(self.__filename, "w", encoding="utf-8") as f:
            json.dump(updated_vacancies, f, indent=4, ensure_ascii=False)

    def clear_file(self):
        """Очищает JSON-файл"""
        with open(self.__filename, "w", encoding="utf-8") as f:
            json.dump([], f)
