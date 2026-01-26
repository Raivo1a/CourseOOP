from pathlib import Path
from unittest.mock import MagicMock, patch

from src.utils import create_vacancy, display_vacancies, get_vacancies, load_vacancies, save_vacancies
from src.vacancy import Vacancy


def test_get_vacancies(mock_hh_api, sample_hh_item):
    mock_hh_api.return_value = MagicMock()
    mock_hh_api.return_value.json.return_value = MagicMock(
        side_effect=[
            {"items": [sample_hh_item]},
            {"items": [sample_hh_item]},
        ]
    )
    vacancies = get_vacancies("Python", "113", num_pages=2)
    assert all(isinstance(v, Vacancy) for v in vacancies)


def test_get_vacancies_empty(mock_hh_api):
    mock_hh_api.return_value = None
    vacancies = get_vacancies("Python", "113", num_pages=1)
    assert len(vacancies) == 0


def test_create_vacancy(sample_hh_item):
    _vacancy = create_vacancy(sample_hh_item)
    assert isinstance(_vacancy, Vacancy)
    assert _vacancy.title == "Python разработчик"


def test_display_vacancies(capsys, sample_vacancy):
    display_vacancies([sample_vacancy])
    captured = capsys.readouterr()
    assert "Название: Python разработчик" in captured.out
    assert "Ссылка: https://example.com/vacancy/123" in captured.out
    assert "Зарплата: 10000 - 100000" in captured.out
    assert "Описание: Требуется python разработчик" in captured.out


def test_display_vacancies_empty(capsys):
    display_vacancies([])
    captured = capsys.readouterr()
    assert "Нет вакансий соответствующих поиску" in captured.out


@patch("src.utils.JSONFileManager.add_vacancy")
def test_save_vacancies(mock_add_vacancy, sample_vacancy, capsys, tmpdir):
    filename: Path = tmpdir / "test_vacancies.json"
    filename_str: str = str(filename)
    save_vacancies([sample_vacancy], filename_str)
    mock_add_vacancy.assert_called_once()
    captured = capsys.readouterr()
    assert f"Сохранено 1 вакансий в {filename_str}" in captured.out


@patch("src.utils.JSONFileManager.get_vacancies")
def test_load_vacancies(mock_get_vacancies, sample_vacancy):
    mock_get_vacancies.return_value = [dict(sample_vacancy)]
    vacancies = load_vacancies("test_vacancies.json")
    assert len(vacancies) == 1
    assert isinstance(vacancies[0], Vacancy)
    assert vacancies[0].title == "Python разработчик"
