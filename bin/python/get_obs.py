import json
import datetime
import pytz
from dateutil import parser
from pathlib import Path

import requests
from requests.auth import HTTPBasicAuth

base_path = Path(__file__).parent.parent
json_path = base_path.joinpath('json', 'secrets.json')
with open(json_path) as json_file:
    data = json.load(json_file)

base_url = 'http://recomputer.local/frost/v1.1'
auth_user = data['username']
auth_pass = data['password']
st_time_str = '2026-12-23T00:00-0500'
#========================================================================
#Functions
#========================================================================
def get_value_time(content, obs_key):
    obss = content[obs_key]
    obs_ls = []
    for obs in obss:
        value = float(obs['result'])
        time = obs['phenomenonTime']
        dt = parser.parse(time)
        dt = dt.astimezone(tz=pytz.timezone('America/New_York'))
        obs_ls.append({'time': dt, 'value': value})
    return obs_ls
#========================================================================
#thing + location
#========================================================================
st_time = parser.parse(st_time_str)
td = datetime.timedelta(days=1)
end_time = st_time + td
print(st_time.isoformat(timespec='minutes'))
print(end_time.isoformat(timespec='minutes'))
req = f'{base_url}/Datastreams(1)?$expand=Observations($filter=phenomenonTime ge {st_time.isoformat(timespec='minutes')} and phenomenonTime le {end_time.isoformat(timespec='minutes')};$orderby=phenomenonTime asc)'
print(req)
get = requests.get(req, auth=HTTPBasicAuth(auth_user, auth_pass))
content = get.json()
obs_ls = get_value_time(content, 'Observations')

if 'Observations@iot.nextLink' in content.keys():
    next_link = content['Observations@iot.nextLink']
    is_next = True
    while is_next:
        get = requests.get(next_link, auth=HTTPBasicAuth(auth_user, auth_pass))
        # print(next_link)
        content = get.json()
        obss = get_value_time(content, 'value')
        obs_ls.extend(obss)
        
        if '@iot.nextLink' in content.keys():
            is_next = True
            next_link = content['@iot.nextLink']
        else:
            is_next = False

value_ls = []
for obs in obs_ls:
    value_ls.append(obs['value'])

print(f'The maximum, minimum and mean temperature of {st_time.date().isoformat()} is\
       {max(value_ls)} degF, {min(value_ls)} degF, {round(sum(value_ls)/len(value_ls),2)} degF respectively')
