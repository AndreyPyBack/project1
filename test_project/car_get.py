import requests

url = 'http://127.0.0.1:8000/car/12001'

response = requests.get(url)
if response.status_code == 200:
    print(response.json())
else:
    print("Ошибка",response.status_code)