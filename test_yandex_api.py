import unittest
import requests


class TestYandexDiskAPI(unittest.TestCase):
    BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"
    TOKEN = "vvorkjwfkdaukuev"

    def setUp(self):
        self.headers = {
            "Authorization": f"OAuth {self.TOKEN}"
        }

    def test_create_folder_success(self):
        folder_name = "test_folder"
        url = f"{self.BASE_URL}/upload?path={folder_name}&overwrite=true"
        response = requests.put(url, headers=self.headers)


        self.assertEqual(response.status_code, 201)


        response_list = requests.get(f"{self.BASE_URL}?path=/{folder_name}", headers=self.headers)
        self.assertEqual(response_list.status_code, 200)
        self.assertIn(folder_name, response_list.json().get("_embedded", {}).get("items", []))

    def test_create_folder_error(self):
        folder_name = "test_folder"
        url = f"{self.BASE_URL}/upload?path={folder_name}&overwrite=false"
        # Сначала создадим папку
        requests.put(url, headers=self.headers)


        response = requests.put(url, headers=self.headers)
        self.assertEqual(response.status_code, 409)


if __name__ == '__main__':
    unittest.main()