# Module 5

## Learning Goals
1. Place the bands and their costs: 2.4 GHz vs sub-GHz, range, duty cycle, interference.
Task 1, Task 2
2. Choose a radio per greenhouse job and defend each choice in one sentence.
Task 1
3. Send ESP-NOW frames and name what the stack skipped.
Task 3
4. Bridge ESP-NOW into MQTT and measure the difference against Wi-Fi/MQTT.
Task 2, Task 4


## Task 01
**LoRa**

- **What does LoRa buy with its link budget, and what does it pay for it?** It buys long range and robust reception from weak signals, even in noisy or obstructed conditions. It pays for that with low data rate, payload size, high latency, seconds of airtime and duty-cycle limits.
- **What is a link budget - what does it do for LoRa, how do you compute it, and why is LoRa special?** A link budget balances every transmitted, gained and lost part of a radio link: `P_tx + G_tx + G_rx - L_cable - path loss >= receiver sensitivity`. It predicts whether a received signal is strong enough and lets LoRa use its very good sensitivity and spreading-factor trade-offs. It is special because LoRa can deliberately trade speed for sensitivity and range much more strongly than typical 2.4 GHz radio links.

**ESP-NOW**

- **Which problem does ESP-NOW simply not have, and which one does it hand you instead?** It is not as dependend on the size of transported message as LoRa, based on the bigger bandwith. It comes at the cost of range.

 It removes Wi-Fi association, DHCP and TCP overhead, so a frame can reach a peer directly in under 2 ms without a broker. In return, it hands you direct peer management: matching MAC addresses, peer/channel coordination, reliability that you must verify, and no built-in routing.
- **How is the approximately 155 dB budget spent?** Transmitter power is the gain into the link, while transmit and receive antenna gains add to it. Cable/connector loss, free-space path loss, foliage and building loss, fading, multipath and polarization mismatch spend the budget. Receiver sensitivity is the minimum remaining signal level that the receiver must meet.

**Computed link budget**

```text
margin = 14 dBm + 2 dBi + 2 dBi - 1 dB - (-137 dBm)
       = 154 dB
free-space loss at 1 km = 91 dB
remaining after 1 km = 154 - 91 = 63 dB
doublings affordable = 63 / 6 = 10.5
free-space distance = 2^10.5 km ≈ 1448 km
```

That simple hundred-of-kilometers result is a blind spot of the free-space model, not a real range; it leaves out terrain, buildings, vegetation, Fresnel-zone clearance, fading and local interference, so the honest greenhouse answer is about 2-15 km rather than hundreds.

**Four job answers**

```text
job       : soil moisture in a tunnel
radio     : LoRaWAN
because   : periodic low-rate measurements benefit from sub-GHz range and low power, while 51-222 B payloads and low duty-cycle operation fit irrigation data
confident : yes, but I would check tunnel obstruction and the gateway's antenna coverage
```

```text
job       : far gate
radio     : LoRa
because   : the deciding constraint is range beyond ordinary Wi-Fi; ESP-NOW only covers about 50-100 m, whereas LoRa is useful over kilometres
confident : no; I could not check whether the gate requires faster-than-LoRa control or whether a LoRa gateway is installed
```

```text
job       : coin-cell button for the night crew
radio     : ESP-NOW
because   : it sends a small 250 B frame in under 2 ms and transmits for microseconds, avoiding persistent Wi-Fi association and avoiding LoRa's airtime waiting
confident : yes only for point-to-point range under about 50-100 m; beyond that, I would need a gateway or LoRa
```

```text
job       : indoor temperature node in the packing shed
radio     : Wi-Fi
because   : it is next to the router, so range and battery life are not the constraints and MQTT integration is already straightforward
confident : yes, assuming the Wi-Fi channel and local signal are reliable
```

## Task 02

3. 
screenshot
link zu Jans Fotos

4. 

## Reflection 5

[Reflection 5](../Reflections/ref05.md)
- die halbe Stunde Erklärungen/Fragen beantworten war sehr hilfreich um das Thema Overlay-Netzwerke zuverstehen und was die Ähnlichkeiten und der Unterschied zu z.b. VPNs sind. 
- die anschließend geschauten Videos waren zwar informativ, allerdings hätte ich eine live vorgetragene Vorlesung besser gefunden. Jedoch war das m.M.n. ein Schritt in die richtige Richtung. Es ist definitiv sehr hilfreich zunächst ein paar erklärende Informationen zu bekommen, um diese Anschließend in Aufgaben zu überprüfen bzw. anzuwenden.