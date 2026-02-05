import requests

elemen = ["Q", "C", "D", "M", "S", "E"]

for e in elemen:
    url = "http://127.0.0.1:5000/upload"

    files = {
        "file": open(f"data_dummy/{e}.csv", "rb")
    }

    data = {
        "division": e,
        "period_type": "daily"
    }

    r = requests.post(url, files=files, data=data)

    print(e, r.status_code, r.text)