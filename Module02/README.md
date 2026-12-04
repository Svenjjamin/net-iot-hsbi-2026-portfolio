# Module 2
## Learning Goals

### Learning Goal 1
 Look at Router Baseline and Round 1, 4, 6

### Learning Goal 2
Look at Round 5

### Learning Goal 3
Look at Round 1-4, 8

### Learning Goal 4
Look at Round 5

## Disclaimer
For this module we made the whole setup on my laptop, so I will mostly supply the screenshots as evidence of our progress, while Jan will mostly provide the correspondings texts.

For the First Steps we used the german instruction by Schmid-Michels, based on Schritt 1-6 instead of Round 1-3 [German instruction](OpenWrt%20auf%20dem%20Cudy%20TR1200%20installieren.md)

## Schritt 1-5
Look at the pictures with the respactive names.
[Bilder Schritt 2-5](./pictures/)

## Round 4 / Schritt 3
Look at the Round 4 labled pictures in the pictures folder.
[mqtt](./pictures/round4_mqtt.png)
[mosquitto](./pictures/round4_setup_mosquitto.png)
[firewall](./pictures/schritt3_firewall_wan.png)

## Round 5
[TCPDump.md](./tcpdump_A.md)

## Round 6
[a Jans Repository Round 6](https://github.com/JaGrHSBI/net-iot-hsbi-2026-portfolio/blob/main/Module02/README.md)

## Round 7
We tried to follow the insctructions but failed at the step to set wan active and read the wan ip adress. You con see in the round 7 pictures.

As a personal experience I already did port forwarding for a personal roleplaying/pen-and-paper session with friends, so they could connect with their computers to mine via FoundryVTT. For that it was necessary to set the needed Port in the Fritzbox Router.

## Round 8
For evidence look at the following pictures:
[ipconfig](./pictures/round8_ipconfig_home.png)
[ping](./pictures/round8_ping.png)
[Heimnetzwerk](./pictures/round8_verbindung_heimnetzwerk.png)

## Round 9
I would run upstream OpenWrt on a router I depend on when it is explicitly supported, there is a reliable recovery method, and I can maintain regular updates and backups. I would avoid it for critical use if a required hardware feature is unsupported or no tested recovery procedure exists. The extra control is worthwhile for a lab or secondary router, while vendor firmware may be preferable for someone who needs integrated support and a guaranteed working telephone or Wi-Fi feature.

Extroot and installing packages through the CLI would be impossible or much harder with locked vendor firmware, as they require an accessible package manager and writable overlay configuration. I would miss vendor-specific features such as Cudy's travel-router mode, automatic firmware support, or the vendor mobile application.





## Reflection 2

[Reflection 2](../Reflections/ref02.md)



## Discussion Log
Gewonnene Erkenntnis: Der Lan-Port muss über DHCP laufen
Nach dem Flash des Routers ändert sich die IP-Adresse umgehend, daher muss man sich beim nächsten mal verbinden mit der neuen IP-Adresse verbinden

Round 01:
    Wir haben den Router komplett zurückgesetzt, um dann mit der gelieferten Datei die gewünschten Einstellungen vorzunehmen.
    Und wir haben dazu eine physiche Ethernet Verbindung genutzt, da diese zuverlässiger und schneller ist, als eine wireless-Verbindnung.

Eduroam zu Radio1 hinzufügen:
    Es ist wichtig, dass nur 1 Netzwerk angezeigt wird. Mehrere parallel erstellte Netzwerke können zu Problemen führen.
    