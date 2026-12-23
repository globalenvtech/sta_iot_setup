# Home Assistant (HA) to SensorThings API (STA) 

## Installing STA on your Raspberry Pi (RPI)

1. Follow the instruction from [Y2I Project](https://chenkianwee.github.io/yun2infinity/docs/01/local-deploy/). Once done you should be able to access your setup with "hostname.local"

2. Make sure your FROST-server is running, go to "hostname.local/frost" [following instructions here](https://chenkianwee.github.io/yun2infinity/docs/01/installation/#check-if-frost-server-is-successfully-configured). You can configure your users role of the FROST-Server following instructions [here](https://chenkianwee.github.io/yun2infinity/docs/02/postgres/)

3. Go to "hostname.local/grafana" and setup the FROST server datasource according to instruction [here](https://chenkianwee.github.io/yun2infinity/docs/02/grafana/).

4. Your FROST-server setup is ready. You can run the Python script from [here](https://chenkianwee.github.io/yun2infinity/docs/02/python/) to test out the setup.

5. Post a Thing and a Datastream following instructions from [here](https://chenkianwee.github.io/yun2infinity/docs/02/python/#post-meta-data-of-the-datastream)


## Installing HA STA custom integration
- [ha-sensorthings Integration](https://github.com/GeoffWilliams/ha-sensorthings)

1. Go to Settings -> Marketplace ->  ⋮ -> Custom repositories -> Add from link -> Paste the following link 
    ```
    https://github.com/GeoffWilliams/ha-sensorthings
    ```

2. You will be asked to login to Github. You will need to have a Github account.

3. Once added, click on it and install. Once installed you will be prompted to setup the FROST server settings.

4. Fill in the observations url of the datastream you want to post to for example, http://127.0.0.1/frost/v1.1/Observations

    :::{figure} ../_static/ha_sta_settings.png
    :width: 100%
    :::

5. Once submitted you can configure the mapping by clicking on the gear icon. Click on Add.

    :::{figure} ../_static/ha_sta_settings2.png
    :width: 100%
    :::

6. Map the Datastream id to the HA entity of interest.

    :::{figure} ../_static/ha_sta_settings3.png
    :width: 100%
    :::

7. If everything is successful we will see observations coming in from HA. Go to http://127.0.0.1/frost/v1.1/Observations and see the observations coming in. If not refer to the troubleshooting from the [github repository](https://github.com/GeoffWilliams/ha-sensorthings)

8. Go to grafana that is installed together with your FROST Server "hostname.local/grafana" and set it up according to instructions [here](https://chenkianwee.github.io/yun2infinity/docs/02/grafana/).

9. Next we will extract data from FROST-Server and do some simple analytics