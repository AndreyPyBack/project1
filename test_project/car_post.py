import requests

url = 'http://192.168.0.110:8000/car-list/'
data = {
    'name': 'Fera',
    'country' : "IT",
    'info': 'Топ тачка за свтои деньги'
}
response = requests.post(url,json=data)
if response.status_code == 201:
    print("Отправка ОК")
else:
    print(response.status_code)