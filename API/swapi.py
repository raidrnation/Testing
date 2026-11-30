import requests
import json

BASE_URL = "https://swapi.dev/api/"
ENDPOINT = "people/"

response = requests.get(BASE_URL + ENDPOINT)
data = response.json()

print(data["results"][4]["name"])
