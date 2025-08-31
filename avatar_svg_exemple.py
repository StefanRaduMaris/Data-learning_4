

import requests
import os

url = 'https://api.dicebear.com/9.x/bottts/svg'

reponse = requests.get(url)
print(reponse.text)
try:
    os.mkdir('Avatar')
except:
    pass

filename = 'Avatar/'+'Avatar.svg'
with open (filename,'wb') as fwriter:
    fwriter.write(reponse.content)
    

