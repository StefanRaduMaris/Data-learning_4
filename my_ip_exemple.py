

import requests
import json
from pprint import pprint

url = 'https://api.ipify.org/?format=json'
reponse = requests.get(url)
reponse_json = reponse.json()
pprint(reponse_json)
ip = reponse_json['ip']
print(ip)