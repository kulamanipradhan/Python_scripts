import requests

response = requests.get("https://api.ipify.org/?format=json")

if response.status_code  == 200:
    data = response.json()
    print("public ip address is",data["ip"])
else:
    print("The status code is",response.status_code)

