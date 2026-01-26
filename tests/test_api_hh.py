from unittest.mock import patch

from src.api_hh import HeadHunterAPI


def test_create_user_agent(hh_api: HeadHunterAPI):
    user_agent = hh_api.create_user_agent()
    assert isinstance(user_agent, str)
    assert "Vacancies" in user_agent


@patch("requests.get")
def test_get_vacancies(mock_get, hh_api):
    mock_response = {
        "items": [{"name": "Python разработчик", "url": "url1"}, {"name": "Java разработчик", "url": "url2"}],
        "found": 2,
        "pages": 1,
        "per_page": 100,
    }
    mock_get.return_value.json.return_value = mock_response

    vacancies = hh_api.get_vacancies("Python", "113", page=0)
    assert isinstance(vacancies["items"], list)
    assert len(vacancies["items"]) == 2
    assert vacancies["items"][0]["name"] == "Python разработчик"
