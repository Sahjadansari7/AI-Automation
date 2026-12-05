import requests

def fetch_tasks():
    url = "https://jsonplaceholder.typicode.com/todos"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        return data

    except requests.exceptions.RequestException as error:
        print("API Error:", error)
        return None