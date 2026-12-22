import json
from pathlib import Path
import requests
from requests.auth import HTTPBasicAuth

base_path = Path(__file__).parent.parent
json_path = base_path.joinpath('json', 'secrets.json')
with open(json_path) as json_file:
    data = json.load(json_file)
        
url = 'http://recomputer.local/frost/v1.1/'
auth_user = data['username']
auth_pass = data['password']
#========================================================================
#observed property
#========================================================================
observed_prop1 = {
    "name": "relative humidity",
    "description": "relative humidity of an object",
    "definition": ""
    }

r1 = requests.post(url+"ObservedProperties", 
                auth=HTTPBasicAuth(auth_user, auth_pass), 
                json=observed_prop1)

print(r1)

#========================================================================
#sensor
#========================================================================
sensor_data1 = {
    "name": "xyz rh sensor",
    "description": "measure rh using xyz method",
    "encodingType": "application/pdf",
    "metadata": ""
    }

r1 = requests.post(url+"Sensors", 
                auth=HTTPBasicAuth(auth_user, auth_pass), 
                json=sensor_data1)
print(r1)