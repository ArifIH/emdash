import requests

url = "http://127.0.0.1:5000/upload"

files = {
    "file": open("contoh_kpi.csv", "rb")
}

data = {
    "division": "QC",
    "period_type": "daily"
}

res = requests.post(url, files=files, data=data)

print(res.text)
