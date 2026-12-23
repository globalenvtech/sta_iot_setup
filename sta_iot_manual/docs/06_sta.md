# Accessing Data from SensorThings API (STA)
- [SensorThings API Data Model](https://fraunhoferiosb.github.io/FROST-Server/extensions/DataModel-SensorThings.html)
- [SensorThings API](https://fraunhoferiosb.github.io/FROST-Server/sensorthingsapi/1_Home.html)

## Accessing Data through HTTP REST API
1. We will be using Python to connect to the FROST-Server. We will need the Python library requests
    ```
    pip install requests python-dateutil pytz
    ```
2. The Python script to connect to the FROST MQTT server.
    ```{dropdown} Connect to the HTTP server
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
    ```

## Accessing Data through MQTT

1. We will be using Python to connect to the FROST-Server MQTT Broker. We will need the Python library paho-mqtt
    ```
    pip install paho-mqtt
    ```
2. The Python script to connect to the FROST MQTT server.
    ```{dropdown} Connect to the MQTT server
        import json
        from pathlib import Path

        import paho.mqtt.client as mqtt
        from paho.mqtt.enums import CallbackAPIVersion

        base_path = Path(__file__).parent.parent
        json_path = base_path.joinpath('json', 'secrets.json')
        with open(json_path) as json_file:
            data = json.load(json_file)

        host = 'recomputer.local'
        port = 1883
        topic = 'v1.1/Datastreams(1)/Observations'
        username = data['username']
        password = data['password']

        def on_subscribe(client, userdata, mid, reason_code_list, properties):
            # Since we subscribed only for a single channel, reason_code_list contains
            # a single entry
            if reason_code_list[0].is_failure:
                print(f"Broker rejected you subscription: {reason_code_list[0]}")
            else:
                print(f"Broker granted the following QoS: {reason_code_list[0].value}")

        def on_unsubscribe(client, userdata, mid, reason_code_list, properties):
            # Be careful, the reason_code_list is only present in MQTTv5.
            # In MQTTv3 it will always be empty
            if len(reason_code_list) == 0 or not reason_code_list[0].is_failure:
                print("unsubscribe succeeded (if SUBACK is received in MQTTv3 it success)")
            else:
                print(f"Broker replied with failure: {reason_code_list[0]}")
            client.disconnect()

        def on_message(client, userdata, message):
            # userdata is the structure we choose to provide, here it's a list()
            print(f"Received `{message.payload.decode()}` from `{message.topic}` topic")

        def on_connect(client, userdata, flags, reason_code, properties):
            if reason_code.is_failure:
                print(f"Failed to connect: {reason_code}. loop_forever() will retry connection")
            else:
                # we should always subscribe from on_connect callback to be sure
                # our subscribed is persisted across reconnections.
                client.subscribe(topic)

        mqttc = mqtt.Client(CallbackAPIVersion.VERSION2)
        mqttc.on_connect = on_connect
        mqttc.on_message = on_message
        mqttc.on_subscribe = on_subscribe
        mqttc.on_unsubscribe = on_unsubscribe

        mqttc.username_pw_set(username, password)
        mqttc.connect(host=host, port=port)
        mqttc.loop_forever()
    ```

