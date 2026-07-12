import requests

try:
    r = requests.get(
        "https://newsapi.org/v2/top-headlines",
        params={
            "country": "us",
            "apiKey": "dfdfd2b3cef34854a6e99b9f3ac288f2"
        },
        timeout=10
    )
    print(r.status_code)
    print(r.text[:200])
except Exception as e:
    print(e)