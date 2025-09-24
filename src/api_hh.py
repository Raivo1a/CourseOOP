import abc
import platform
from abc import ABC

import requests


class ApiClient(ABC):
    """Абстрактный класс для работы с API с вакансиями"""

    def __init__(self):
        pass

    @abc.abstractmethod
    def get_vacancies(self, search: str, area: str, page: int = 0):
        pass


class HeadHunterAPI(ApiClient):
    """Класс для работы с API hh.ru"""

    def __init__(self):
        super().__init__()
        self.__base_url = "https://api.hh.ru"
        self.__headers = {"User-Agent": self.create_user_agent()}

    def create_user_agent(self) -> str:
        """Функция создает user-agent строку"""
        os_name = platform.system()
        os_version = platform.version()
        architecture = platform.machine()
        python_version = platform.python_version()
        requests_version = requests.__version__

        app_name = "Vacancies"
        version = "1.0"

        user_agent = (
            f"{app_name}/{version} ({os_name} {os_version}; "
            f"{architecture}) Python/{python_version} Requests/{requests_version}"
        )
        return user_agent

    def get_vacancies(self, search: str, area: str, page: int = 0):
        """Получает список вакансий по заданному запросу"""
        url = f"{self.__base_url}/vacancies"
        params = {
            "text": search,
            "area": area,
            "page": page,
            "per_page": 100,
        }
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data: dict = response.json()
            if "items" not in data:
                print("Ключ не найден")
                return None
            return data
        except requests.exceptions.RequestException:
            print("Ошибка получения вакансий")
            return None
