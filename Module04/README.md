# Module 4

## Learning Goals
1. Explain the MQTT mechanisms — topic hierarchy, QoS levels, retained messages, and the Last Will and Testament — and place MQTT against CoAP and HTTP on the wire: what each costs in transport, latency, and security posture. The layer model itself is Module 1's job, not a second lecture here.

[Task 1]()
[Task 2]()
[Task 3]()

2. Build a command-and-dashboard flow on your pod's Node-RED on the class cluster.
[Task 1]()
[Task 4]()

3. Write an event-driven integration service in Python on your own machine with paho-mqtt, and a small one in MicroPython on the router where the service fits.
[Task 4]()

4. Simulate a device before it exists — a fake AC unit with a temperature and an on/off HVAC — and then swap the simulation for another publisher without changing a line downstream.
[Task 4]()

## Task 01
Dieses Tutorial zu Nodered Dashboards hat mir etwas mehr geholfen, dieser Aufgabe nachzugehen: https://www.youtube.com/watch?v=DFNv91TTt68

1. 
[screenshot 01.1.0](./pictures/task01-1-0.png)
[screenshot 01.1.1](./pictures/task01-1_1.png)

2. running the curl command 
curl.exe -i -X POST "http://ulno-oldplex04.hsbi01.ulno.mesh:18081/warehouse/temp" -H "Content-Type: application/json" --data-raw "{\"source\":\"curl-laptop\",\"temp\":21.7,\"hvac\":\"off\"}"

resulted in following output:
[screenshot 02.1](./pictures/task01-2_1.png)

3. 
[link zu createjson.py](createjson.py)
[screenshot 03-1](./pictures/task01-3-1.png)

4. After stopping the sender, the last recieved Info is displayed on the the dashboard.
[Dashboard](./pictures/task01-4-0.png)
[Terminal](./pictures/task01-4-1.png)
After running it again, the dashboard is diplaying the information it recieves normally.
This is HTTP’s stateless behavior: the endpoint does not need to know whether the sender stopped or restarted. The dashboard simply stays at its last reading until another request arrives.

After disabling:
[Disable Httpin](./pictures/task01-4-disable_httpin.png)

[Disable Http Response](./pictures/task01-4-disable_http_response.png)

5. 
What did your sender have to know?

    It needed the receiver’s host and port, the /warehouse/temp path, that the method is POST, and the JSON field names and types (temp, hvac, and optionally source). It also needed a network route to that endpoint.

What changes for a second consumer, and who changes it?

    With this direct HTTP setup, the sender targets a particular endpoint. To deliver the reading to another consumer, someone must add another destination—either change the sender to POST to a second URL, or change Node-RED to forward readings to the second consumer. In the Frachtflow story, the sender/integration owner or the Node-RED flow owner has to make that change, and the second consumer needs a reachable endpoint. That coupling is one reason to explore MQTT: a publisher can publish once, while consumers subscribe independently.

## Task 02
[a Jans ReadMe Round 2](https://github.com/JaGrHSBI/net-iot-hsbi-2026-portfolio/blob/main/Module04/README.md)


## Task 03
1. [coap response](./pictures/task03_1_different_terminals.png)
Both terminals/laptops are on the same subnet, so they can send packets directly to each other. The sender discovers the laptop’s local hardware address using ARP and sends the UDP packet over the LAN. The router does not need to forward traffic between them.

2. [Screenshot LuCI Port Forwarding](./pictures/task03-2.png)

3. [Node Red CoAP - No Debug Signal](./pictures/task03-3.png)
[Node Red CoAP Request Node](./pictures/task03-3.png)
As seen in the screenshot the corresponding debug node, didnt produce any output and we couldnt figure out why. To get the coap response within a terminal and another laptop clearly worked as you can see in the screenshots in step 1, no information arrived via coap in Node-Red. So we also couldnt break the coap interface as stated in step 4.

4. see step 3.

5. Because step 3 didn´t work as intended, we are not able to observe the differences from UDP to TCP directly in our project, so had to do the research on our own and this the conclusion we would draw:
UDP bought CoAP a lightweight, connectionless transport without TCP connection setup, but it cost the reliability and ordering of a TCP stream, so delivery needs application-level handling and each reachable CoAP server needs a path through the router.

## Task 04
[Jans ReadMe Round 2](https://github.com/JaGrHSBI/net-iot-hsbi-2026-portfolio/blob/main/Module04/README.md)


## Reflection 4

[Reflection 4](../Reflections/ref04.md)
