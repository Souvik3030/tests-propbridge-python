import requests


class TestLocationSearch:
    def setup_method(self):
        self.session = requests.Session()
        self.base_url = "http://192.168.1.20:8000/api/locations_search"

    def test_location_with_query(self):
        """
        Test with the normal behaviour by providing the location query
        """

        payload = {"query": "Dubai"}

        response = self.session.get(url=self.base_url, params=payload)
        data = response.json()
        results = data.get("results", {})

        assert response.status_code == 200
        assert isinstance(results, list)  # to check if isInstance with results, list

        # Validate at least one result
        assert len(data.get("results")) > 0

        # Validate fields
        for item in results:
            assert "id" in item
            assert "name" in item

    def test_location_empty_query(self):
        """
        Test if there are not location in query
        """
        # check for the empty query
        payload = {"query": ""}

        response = self.session.get(url=self.base_url, params=payload)
        # response = requests.get(url=BASE_URL, params=payload)
        assert response.status_code in [200, 400]

        data = response.json()
        assert "results" in data

    def test_location_no_results(self):
        """
        Test if there are random location in route
        """
        payload = {"query": "adfaf"}  # random value will return no result

        response = self.session.get(url=self.base_url, params=payload)
        # response = requests.get(url=BASE_URL, params=payload)
        assert response.status_code == 200

        data = response.json()  # {"results": ...}

        assert data.get("results") == [] or len(data.get("results")) == 0

    def test_location_result_type(self):

        payload = {"query": "adfaf"}  # random value will return no result

        response = self.session.get(url=self.base_url, params=payload)
        # response = requests.get(url=BASE_URL, params=payload)
        assert response.status_code == 200

        data = response.json()  # {"results": ...}

        for item in data.get("results", []):
            assert isinstance(item["id"], int)
            assert isinstance(item["name"], str)
