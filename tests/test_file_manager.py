from src.file_manager import JSONFileManager


def test_json_file_manager_add_vacancy(json_file_manager: JSONFileManager):
    vacancy = {"title": "Test Vacancy", "url": "test_url"}
    json_file_manager.add_vacancy(vacancy)
    vacancies = json_file_manager.get_vacancies()
    assert len(vacancies) == 1
    assert vacancies[0]["title"] == "Test Vacancy"


def test_json_file_manager_get_vacancies(json_file_manager: JSONFileManager):
    vacancy1 = {"title": "Test Vacancy 1", "url": "test_url_1"}
    vacancy2 = {"title": "Test Vacancy 2", "url": "test_url_2"}
    json_file_manager.add_vacancy(vacancy1)
    json_file_manager.add_vacancy(vacancy2)
    vacancies = json_file_manager.get_vacancies()
    assert len(vacancies) == 2
    assert vacancies[0]["title"] == "Test Vacancy 1"
    assert vacancies[1]["title"] == "Test Vacancy 2"


def test_json_file_manager_delete_vacancy(json_file_manager: JSONFileManager):
    vacancy1 = {"title": "Test Vacancy 1", "url": "test_url_1"}
    vacancy2 = {"title": "Test Vacancy 2", "url": "test_url_2"}
    json_file_manager.add_vacancy(vacancy1)
    json_file_manager.add_vacancy(vacancy2)
    json_file_manager.delete_vacancy("test_url_1")
    vacancies = json_file_manager.get_vacancies()
    assert len(vacancies) == 1
    assert vacancies[0]["title"] == "Test Vacancy 2"


def test_json_file_manager_clear_file(json_file_manager: JSONFileManager):
    vacancy = {"title": "Test Vacancy", "url": "test_url"}
    json_file_manager.add_vacancy(vacancy)
    json_file_manager.clear_file()
    vacancies = json_file_manager.get_vacancies()
    assert len(vacancies) == 0
