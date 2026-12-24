# Camera that reports in

<picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/card-iot.svg"><img src="../assets/light/card-iot.svg" width="520" alt="A camera finding objects and sending results over MQTT"></picture>

A Raspberry Pi 4 that finds objects in live video with YOLO, then sends what it found to another computer over MQTT. Built in Python, January to March 2025.

```mermaid
flowchart LR
  cam[Camera] --> pi[YOLO on the Pi] --> mqtt[MQTT over Wi-Fi] --> host[Live view on the host]
```

The detection happens on the device, so only the results travel over the network.

[Back to my profile](https://github.com/nahian-sajid)
