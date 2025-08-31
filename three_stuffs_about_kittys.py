

import requests
import json
from pprint import pprint
url = 'https://catfact.ninja/fact'

for i in range(3):
    reponse = requests.get(url)
    reponse_json = reponse.json()
    print(reponse_json['fact'])
    fact = reponse_json['fact']
    with open('Three stuffs about cats','a') as fwiter:
        fwiter.write(f'{fact} \n')

