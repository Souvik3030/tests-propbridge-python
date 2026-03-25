import requests


def test_response_success():
    url = "http://192.168.1.20:8000/api/new_projects_search"

    payload = {
        "page": 0,
    }
    response = requests.post(url, json=payload)

    assert response.status_code == 200
    assert isinstance(response.json(), dict)
