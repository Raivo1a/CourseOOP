import os
from pathlib import Path
from unittest.mock import patch

import pytest

from src.api_hh import HeadHunterAPI
from src.file_manager import JSONFileManager
from src.vacancy import Vacancy


@pytest.fixture
def hh_api() -> HeadHunterAPI:
    return HeadHunterAPI()


@pytest.fixture
def json_file_manager(tmpdir: Path):
    filename = tmpdir / "test_vacancies.json"
    file_manager = JSONFileManager(str(filename))
    yield file_manager
    if os.path.exists(str(filename)):
        os.remove(str(filename))


@pytest.fixture
def sample_hh_item():
    return {
        "name": "Python разработчик",
        "url": "https://example.com/vacancy/123",
        "salary": {"from": 10000, "to": 100000, "currency": "RUR"},
        "snippet": {"requirement": "Python"},
    }


@pytest.fixture
def sample_vacancy():
    return Vacancy(
        title="Python разработчик",
        url="https://example.com/vacancy/123",
        salary_from=10000,
        salary_to=100000,
        description="Требуется python разработчик",
    )


@pytest.fixture
def mock_hh_api():
    with patch("src.utils.HeadHunterAPI") as MockHeadHunterAPI:
        mock_api = MockHeadHunterAPI.return_value
        yield mock_api
