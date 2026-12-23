import requests

def test_1():
    response = requests.get("https://www.example.com")
    assert response.status_code == 200
    print(response.text)
    print(response.headers)

def test_params():
    url = "https://api.github.com/search/repositories"
    params = {
    "q": "python",
    "sort": "stars",
    }
    response = requests.get(url, params=params)
    json_resp = response.json()
    assert json_resp["total_count"] > 0

def test_post():
    url = "https://httpbin.org/post"
    data = {
        "usermame": "Peter Parker",
        "password": "spider.mane",
    }
    response = requests.post(url, json=data)
    print(response.text)
    print(response.status_code)