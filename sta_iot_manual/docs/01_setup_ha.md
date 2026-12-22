---
authors: 
  - Kian Wee Chen
date: 2026-12-10
---
# Installing Home Assistant (HA) on your RaspberryPi (RPI)-Based Computer

## Install Docker on your system
The guide is written based on the instructions provided by official Docker website [here](https://docs.docker.com/engine/install/debian/)

1. Remove any old Docker installations. If your RPI computer is new, this will probably tell you none of this packages are installed.
    ```
    sudo apt remove $(dpkg --get-selections docker.io docker-compose docker-doc docker-buildx podman-docker containerd runc | cut -f1)
    ```

2. Add the Docker apt repository to your RPI OS.
    ```
    # Add Docker's official GPG key:
    sudo apt update
    sudo apt install ca-certificates curl
    sudo install -m 0755 -d /etc/apt/keyrings
    sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
    sudo chmod a+r /etc/apt/keyrings/docker.asc

    # Add the repository to Apt sources:
    sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
    Types: deb
    URIs: https://download.docker.com/linux/debian
    Suites: $(. /etc/os-release && echo "$VERSION_CODENAME")
    Components: stable
    Architectures: $(dpkg --print-architecture)
    Signed-By: /etc/apt/keyrings/docker.asc
    EOF

    sudo apt update
    ```
3. Install Docker.
    ```
    sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ```

4. Check the version of Docker installed.
    ```
    docker -v
    ```

## Install Home Assistant (HA) on your RPI
The guide is written based on the instructions provided by official HA website [here](https://www.home-assistant.io/installation/raspberrypi-other/#install-home-assistant-container)

1. Create a folder on your home directory to store your config file.
    ```
    mkdir ~/ha_config
    ```
2. Create a ha_install directory.
    ```
    mkdir ~/ha_install
    ```
3. Go into the directory and create a compose.yaml file for docker.
    ```
    cd ~/ha_install
    nano compose.yaml
    ```
    Copy and pase the following content into compose.yaml file. Remember to change YOUR_DIRECTORY to a file path where you want to store your config files.
    ```
    services:
        homeassistant:
            container_name: homeassistant
            image: "ghcr.io/home-assistant/home-assistant:stable"
            privileged: true
            restart: unless-stopped
            stop_grace_period: 60s
            environment:
                - TZ=America/New_York
            volumes:
                - YOUR_DIRECTORY/ha_config:/config
                - /run/dbus:/run/dbus:ro
            network_mode: host
    ```

4. Run the container by executing the following command.
    ```
    sudo docker compose up -d
    ```

5. Once it is installed, check if the container is running with the following command.
    ```
    sudo docker ps 
    ```
    You should see the HA container running from the result.
    ```
    CONTAINER ID   IMAGE                                          COMMAND   CREATED         STATUS              PORTS     NAMES
    54dfds1f231   ghcr.io/home-assistant/home-assistant:stable   "/init"   7 minutes ago   Up About a minute             homeassistant
    ```

6. You can access the HA through a website. First you need to know the hostname of your RPI. Launch raspi-config with the following command.
    ```
    sudo raspi-config
    ```
    Go to System Options -> Hostname you will see the hostname of the RPI. Now you can visit the HA website by going to the browser and typing in the following url. Remember to change HOSTNAME to the actual hostname of your RPI.
    ```
    http://HOSTNAME.local:8123/onboarding.html
    ```
## Onboarding your HA
The guide is written based on the instructions provided by official HA website [here](https://www.home-assistant.io/getting-started/onboarding/)

1. Once you are at the welcome page, click on 'Create my smart home'. Follow the instructions.

2. Once configuration is completed. You will be greeted with the HA homepage as shown. Now it is time to have a basic understanding of the concepts and terminology used in HA.
:::{figure} ../_static/ha_homepage.png
:width: 100%
:::

2. Understanding concepts and terminology of HA
    - ***Integrations***: software that enables HA to connect to other software/platforms.
    - ***Devices and Services***
        - Devices can represent a physical device with multiple sensors. The sensors are entities associated with the device.
        - Services are not physical devices, for example an online provider like a weather service. The service will have temperatures and humidity as associated entities.
    - ***Entities***: basic building blocks of HA. It is usually a sensor, actor or function, and is usually part of a device.
    - ***Areas***: grouping of devices and entities that represent an area or a room.
    - ***Automations***: a series of steps when something changes. **When**, **And if**, **Then do**. For more information refer to [here](https://www.home-assistant.io/docs/automation/basics/)
    - ***Scripts***: a saved list of steps that run when manually started by the user. It can be used for a button, when the button is pressed the script runs. It can also be triggered by an automation. Unlike Automation it does not run by itself. For more information refer to [here](https://www.home-assistant.io/docs/script/).
    - ***Scenes***: predefined settings for your devices. For e.g. Movie night scene will dim the lights, switch on TV and close the blinds. For more information refer to [here](https://www.home-assistant.io/integrations/scene/).
    - ***Apps***: applications that run alongside HA. Apps are only available on HA operating system and not on containers. For more information refer to [here](https://www.home-assistant.io/docs/apps-and-integrations/#apps).