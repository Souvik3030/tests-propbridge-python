import requests


def main():

    url = "http://192.168.1.20:8000/api/locations_search/"

    payload = {"query": "Dubai"}

    response = requests.get(url=url, params=payload)
    data = response.json()
    print(data.get("results"))


if __name__ == "__main__":
    main()
