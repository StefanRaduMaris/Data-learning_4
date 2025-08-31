

import requests 
import json
from pprint import pprint
import pycountry


url = f'https://api.nationalize.io/'
name = 'Ion'
wanted_name = requests.get(url,params={'name': name})
print(wanted_name.request.url)
print(wanted_name.status_code)
pprint(wanted_name.json())
best_prob = wanted_name.json()
prob = best_prob['country'][0]['country_id']

try: 
    prob_with_pycountry=pycountry.countries.get(alpha_2=prob).name
    print(f'Numele {name} vine cel mai probabil din {prob_with_pycountry}')
except:
    print('Country not found')
