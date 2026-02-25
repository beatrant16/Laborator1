import requests

# Cerem date de la API-ul de vreme pentru București
url = "https://api.open-meteo.com/v1/forecast?latitude=44.43&longitude=26.10&current_weather=true"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    temp = data['current_weather']['temperature']
    print(f"Succes! Temperatura actuală în București este de {temp} grade Celsius.")
else:
    print("Eroare la conectarea cu API-ul de vreme.")