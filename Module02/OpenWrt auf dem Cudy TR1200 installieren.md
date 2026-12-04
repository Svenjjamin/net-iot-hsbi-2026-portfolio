# OpenWrt auf dem Cudy TR1200 installieren

9. November 2026 · Fabian Schmid-Michels

## Überblick

OpenWrt kommt in zwei Schritten auf den TR1200: zuerst eine von Cudy signierte Zwischenfirmware über die Original-Weboberfläche, danach das offizielle OpenWrt-Image per Sysupgrade. Ein Öffnen des Geräts ist dafür nicht nötig; der Vorgang dauert etwa 15 Minuten.

| Merkmal | TR1200 v1 |
| --- | --- |
| SoC | MediaTek MT7628AN, 1 Kern MIPS 24KEc, 580 MHz |
| Flash / RAM | 16 MB SPI-NOR (XMC 25QH128C) / 128 MB DDR2 |
| WLAN 2,4 GHz | MT7628AN, b/g/n |
| WLAN 5 GHz | MT7613BEN, a/n/ac (ohne DFS-Kanäle wenn als Access-Point) |
| Ethernet | 1× WAN + 1× LAN, je 100 Mbit/s |
| USB | 1× USB 2.0 |
| Strom | 5 V / 2 A über USB-C |
| OpenWrt-Target | ramips/mt76x8 |

Die Anleitung gilt nur für Hardware-Version **v1** (Typenschild auf der Unterseite).

## Voraussetzungen

Benötigt werden ein Rechner mit LAN-Anschluss, ein Netzwerkkabel und zwei Firmware-Dateien.

- Cudy TR1200 **v1** mit Original-Firmware, Netzteil (5 V / 2 A, USB-C)
- PC oder Laptop mit Ethernet-Port (ggf. USB-Ethernet-Adapter) und Netzwerkkabel
- **Zwischenfirmware** von Cudy: `openwrt-tr1200-transition-firmware.bin`
- **OpenWRT mit Paketen für extroot**: `openwrt-25.12.6-cudy_tr1200-v1-squashfs-sysupgrade-custom.bin`
- Alternativ: **OpenWrt-Image selbst erzeugen**: im [Firmware Selector für den Cudy TR1200](https://firmware-selector.openwrt.org/?version=25.12.6&target=ramips%2Fmt76x8&id=cudy_tr1200-v1). Pakete: apk-mbedtls base-files ca-bundle dnsmasq dropbear firewall4 fstools kmod-gpio-button-hotplug kmod-leds-gpio kmod-mt7603 kmod-nft-offload libc libgcc libustream-mbedtls logd mtd netifd nftables odhcp6c odhcpd-ipv6only ppp ppp-mod-pppoe swconfig uci uclient-fetch urandom-seed urngd wpad-basic-mbedtls kmod-usb2 kmod-usb-ohci kmod-usb-ledtrig-usbport kmod-mt7615e kmod-mt7663-firmware-ap luci luci-app-attendedsysupgrade -wpad-basic-mbedtls wpad-openssl wpa-cli block-mount kmod-fs-ext4 e2fsprogs kmod-usb-storage fdisk
- Optional: SHA256-Prüfsumme des Images mit dem Wert im Firmware Selector vergleichen (Windows: `certutil -hashfile <datei> SHA256`, im Ordner mit der Datei ausführen)

**Kommandozeile: in den Ordner mit den Dateien wechseln**

Befehle, die eine Datei vom Rechner verwenden (`certutil`, `scp`, `cd` etc.), müssen in dem Ordner ausgeführt werden, in dem die Datei liegt; sonst meldet der Befehl, dass die Datei nicht gefunden wurde. Liegen die Dateien z. B. im Download-Ordner der Windows-Nutzerin `erika`:

1. Rechtsklick auf den Startknopf → **Terminal** (PowerShell) öffnen.
2. In den Ordner wechseln und den Inhalt kontrollieren:

   ```powershell
   cd C:\Users\erika\Downloads    (Beispiel)
   dir *.bin, *.sh
   ```

   Kürzer und unabhängig vom Nutzernamen: `cd ~\Downloads`. Unter Linux und macOS: `cd ~/Downloads`.

Alternativ im Explorer den Ordner öffnen, Rechtsklick auf eine freie Stelle → **Im Terminal öffnen**. Für `ssh` allein und für alle Befehle, die auf dem Router laufen, spielt der Ordner auf dem Computer keine Rolle.

## Schritt 1: Zwischenfirmware flashen

Die Original-Firmware akzeptiert nur RSA-signierte Images; Cudys Zwischenfirmware ist ein so signiertes OpenWrt.

1. Router einschalten und ca. 1 Minute warten.
2. Verbinden mit dem Cudy WLAN. Die Daten dafür stehen auf der Unterseite des Routers. Eventuelle Fehlermeldungen, dass darüber kein Internet verfügbar ist ignorieren und im WLAN bleiben.
3. Im Browser `http://192.168.10.1/` öffnen und ein temporäres Passwort vergeben (z.B. abcABC123).
4. Die Adresszeile im Browser anpassen, sodass nun `http://192.168.10.1/cgi-bin/luci/` aufgerufen wird.
5. Zum Menüpunkt Erweiterte Einstellungen wechseln.
6. Auf `System -> Firmware` klicken. Dann auf `Durchsuchen...`
7. Die auf Ihren Computer vorher heruntergeladene Datei `openwrt-tr1200-transition-firmware.bin` auswählen.
8. MD5 prüfen: `62180e158bb123193a5eb8878adff942` und wenn die Zahl übereinstimmt das Upgrade starten durch Klick auf `Fortfahren`.
9. **2–3 Minuten warten**, bis der Router neu gestartet ist. Nicht ausschalten!
10. Ab hier brauchen Sie nun zwingend zumindest für kurze Zeit eine LAN-Verbindung zum Router. Verbinden Sie ein Netzwerkkabel mit dem LAN-Port des Routers. Leihen Sie sich dazu falls nötig einen USB-Ethernet Adapter aus.
11. `http://192.168.1.1/` öffnen: Es erscheint die OpenWrt-Oberfläche LuCI. Anmeldung als `root` ohne Passwort.

## Schritt 2: Offizielles OpenWrt installieren

Die Zwischenfirmware wird sofort durch das aktuelle Stable-Release ersetzt, Einstellungen werden dabei verworfen.

**Variante A – über LuCI (empfohlen):**

1. In LuCI **System → Backup / Flash Firmware** öffnen.
2. Unter „Flash new firmware image“ die Sysupgrade-Datei auswählen.
3. **Keep settings** deaktivieren, **Force upgrade** aktivieren, dann **Continue** klicken.

![Dialog „Flash image?“ mit deaktiviertem „Keep settings“ und aktiviertem „Force upgrade“](screenshot-openwrt-upgrade-warning.png)

4. Ca. 3 Minuten warten, bis die Status-LED wieder dauerhaft leuchtet.
5. Erneut `http://192.168.1.1/` öffnen; unter **Status → Overview** muss die neue Version (25.12.6) stehen.

**Variante B – per SSH (z. B. für Übungen auf der Kommandozeile):**

Das Terminal muss im Ordner mit der Sysupgrade-Datei stehen (siehe Voraussetzungen), sonst findet `scp` die Datei nicht.

```bash
cd C:\Users\erika\Downloads     # Beispiel: Ordner mit dem Image
scp -O openwrt-25.12.6-cudy_tr1200-v1-squashfs-sysupgrade-custom.bin root@192.168.1.1:/tmp/
ssh root@192.168.1.1
sysupgrade -n -F /tmp/openwrt-25.12.6-cudy_tr1200-v1-squashfs-sysupgrade-custom.bin
```

Das Image muss im RAM (`/tmp`) liegen, `-n` verwirft die alte Konfiguration, `-F` (Force) überspringt die Image-Prüfung. Die Prüfung schlägt hier an, weil die Zwischenfirmware das Gerät als `cudy,tr1200` meldet, das Image aber nur `cudy,tr1200-v1` kennt (dieselbe Meldung wie in Variante A).

## Schritt 3: Erstkonfiguration

Zuerst ein Root-Passwort setzen, dann WLAN einschalten; erst danach geht der Router in Schritt 4 per eduroam ins Internet. Ein Internetzugang über den WAN-Port steht im Kurs nicht zur Verfügung.

1. **Root-Passwort:** System → Administration → Router Password. Damit wird auch SSH abgesichert. Achtung: Mit den root-Passwort kann später das im Klartext gespeicherte HSBI-Passwort auslesen! Eine Person aus der Gruppe sollte also ein Passwort wählen, welches vor den anderen Gruppemmitgliedern geheim bleibt.
2. **WLAN:** Network → Wireless; nur **radio0 (2,4 GHz)** einrichten: beim Interface auf **Edit**, unter *General Setup* die ESSID auf `iotempire<gruppennummer>` ändern (z. B. `iotempire07`), unter *Wireless Security* Encryption **WPA2-PSK/WPA3-SAE Mixed Mode** mit einem Key (= WLAN-Passwort) setzen, Land auf **DE** stellen, speichern (`Save`) und in der Liste unter radio0 auf **Enable** klicken. radio1 (5 GHz) bleibt aus; es wird in Schritt 4 zum eduroam-Client.
3. **Zeitzone:** System → System → Timezone *Europe/Berlin* -> Save&Apply.
4. **Pakete (optional):** Erst möglich, sobald der Router in Schritt 4 über eduroam Internet hat. Ab OpenWrt 25.12 ist `apk` der Paketmanager (statt `opkg`). Beispiel: `apk update && apk add nano`. Bei 16 MB Flash bleibt nur wenig Platz für Zusatzpakete. In der Weboberfläsche können auch Pakete installiert werden und System -> Software.

Standard-Netzaufteilung nach der Installation:

| Interface | Port | Konfiguration |
| --- | --- | --- |
| br-lan | LAN-Port (eth1) + WLAN | 192.168.1.1/24, DHCP-Server |
| wan | WAN-Port (eth0) | DHCP-Client |

## Schritt 4: eduroam als Uplink (WLAN-Client)

Der TR1200 meldet sich per WLAN im eduroam an und reicht den Zugang über LAN-Port und das zweite Funkmodul an die eigenen Geräte weiter. Das verteilte Image enthält bereits das volle `wpad` (als wpad-openssl) und ca-bundle; einzurichten sind nur ein Interface `wwan` in der Firewall-Zone `wan` und ein auf Client umgestelltes WLAN-Interface.

**HSBI-Parameter**

| Einstellung | Wert |
| --- | --- |
| SSID | `eduroam` |
| Verschlüsselung | WPA2-EAP (WPA2-Enterprise, AES/CCMP) |
| EAP-Methode | PEAP |
| Innere Authentifizierung | EAP-MSCHAPV2 |
| Identität | HSBI-Kennung mit `@hsbi.de` |
| Wurzelzertifikat | HARICA TLS RSA Root CA 2021 (im Paket `ca-bundle` enthalten) |
| Domain-Suffix des RADIUS-Servers | `radius.hsbi.de` |

Für eduroam wird **radio1 (5 GHz)** verwendet. Als Client kommt es auch auf DFS-Kanäle (getestet an der HSBI: Kanal 100, 5500 MHz).

**4.1 Pakete prüfen**

Im verteilten Image sind `wpad-openssl` (WPA2-Enterprise für Client und Access Point) und `ca-bundle` (Wurzelzertifikate) bereits enthalten. Kontrolle per Webinterface unter System -> Software -> Installed.

**4.2 Interface `wwan` anlegen und der Zone `wan` zuordnen**

In LuCI:

1. Network → Interfaces → **Add new interface**: Name `wwan`, Protocol **DHCP client**, Device leer lassen → **Create interface**.
2. Im Reiter **Firewall Settings** die Zone **wan** wählen → **Save** → **Save & Apply**.

Oder per SSH:

```bash
uci set network.wwan=interface
uci set network.wwan.proto='dhcp'
uci commit network
uci add_list firewall.@zone[1].network='wwan'   # @zone[1] = Zone "wan" in der Standardkonfiguration
uci commit firewall
service network reload
service firewall restart
```

Prüfen mit `uci show firewall.@zone[1]`: `name='wan'` und `wwan` in der Liste `network`.

**4.3 WLAN-Interface auf Client umkonfigurieren**

In LuCI unter Network → Wireless beim Interface von **radio1** auf **Edit**:

1. Auf der Geräteseite von radio1 Country Code **DE** setzen.
2. Reiter *General Setup*: Mode **Client**, ESSID `eduroam`, Network nur **wwan** (lan abwählen).
3. Reiter *Wireless Security*: Encryption **WPA2-EAP**, EAP-Method **PEAP**, Authentication **EAP-MSCHAPV2**.
4. Identity `kennung@hsbi.de`, Password = HSBI-Passwort.
5. **Use system certificates** aktivieren.
6. **Certificate constraint (Domain)** -> `radius.hsbi.de` eintragen.
6. **Save** und dann das Funkmodul aktivieren mit einem Klick auf **Enable** in der Liste unter radio1.

Oder: Per SSH (Kennung und Passwort ersetzen):

```bash
uci set wireless.radio1.country='DE'
uci set wireless.radio1.disabled='0'
uci set wireless.default_radio1.mode='sta'
uci set wireless.default_radio1.network='wwan'
uci set wireless.default_radio1.ssid='eduroam'
uci set wireless.default_radio1.encryption='wpa2'
uci set wireless.default_radio1.eap_type='peap'
uci set wireless.default_radio1.auth='EAP-MSCHAPV2'
uci set wireless.default_radio1.identity='kennung@hsbi.de'
uci set wireless.default_radio1.password='GEHEIM'
uci set wireless.default_radio1.ca_cert='/etc/ssl/certs/ca-certificates.crt'
uci set wireless.default_radio1.domain_suffix='radius.hsbi.de'
uci commit wireless
wifi reload
```

**4.4 Verbindung prüfen**

Network -> Interfaces -> In der Liste nach `wwan` suchen. Rechts daneben muss eine IPv4 stehen, z.B. 10.132.94.254/17.

Oder Details per SSH:

```bash
logread -e wpa_supplicant | tail -n 20   # erwartet: CTRL-EVENT-CONNECTED
ifstatus wwan | grep '"address"'          # IP-Adresse aus dem eduroam
ping -c 3 openwrt.org
```

In LuCI zeigt Network → Wireless bei radio1 die Signalstärke, Status → Overview -> Network die Adresse von `wwan`.

**Hinweise**

- Domain-Suffix und Zertifikat nicht weglassen: Ohne Prüfung des Servers kann ein gefälschter Access point namens „eduroam“ Kennung und Passwort abgreifen.
- Das Passwort steht im Klartext in `/etc/config/wireless` und in jedem Backup. Router mit eigenem Konto nicht weitergeben!
- Ist eduroam nicht in Reichweite, bleibt `wwan` ohne Verbindung. Der WAN-Port funktioniert als Kabel-Uplink weiterhin parallel, im Kursraum gibt es darüber aber kein Internet. Zuhause verbinden Sie am besten Ihren eigenen Router mit einem Kabel mit dem WAN-Port des Cudy Routers, um darüber Internetzugang zu erhalten. Alternativ können Sie auch als WLAN-Client Internet erhalten, allerdings müsste dazu ständig das WLAN von eduroam zu dem home-WLAN umkonfiguriert werden. Eine Alternative könnte `luci-app-travelmate` sein.
- Hintergrund: [OpenWrt Wiki: Wireless-Konfiguration](https://openwrt.org/docs/guide-user/network/wifi/basic) (Abschnitt WPA Enterprise).

## Schritt 5: Speicher per USB-Stick erweitern (Extroot)

Mit Extroot liegt das beschreibbare Overlay auf einem USB-Stick statt im 16-MB-Flash; danach ist Platz für beliebige Pakete. Das Skript `openwrt-extroot-setup.sh` erledigt alles in einem Lauf und startet den Router am Ende neu.

**Voraussetzungen**

- Schritt 4 erledigt: Der Router hat über eduroam Internet. Das Skript lädt eventuell fehlende Pakete nach; im verteilten Image sind sie bereits enthalten, Internet wird aber für alle weiteren Pakete gebraucht.
- USB-Stick ab 1 GB im USB-Port. **Alle Daten auf dem Stick werden gelöscht!**
- SSH-Zugang als `root`

**Ablauf**

1. Im Terminal in den Ordner wechseln, in dem `openwrt-extroot-setup.sh` liegt (siehe Voraussetzungen), und das Skript auf den Router kopieren:

   ```bash
   cd C:\Users\erika\Downloads     # Beispiel: Ordner mit dem Skript
   scp -O openwrt-extroot-setup.sh root@192.168.1.1:/tmp/
   ```

Falls Sie schon einen anderen Key für diese IP hinterlegt haben müssen sie diesen vorher entfernen: `ssh-keygen -R 192.168.1.1`

2. Per SSH anmelden und das Skript starten (Standard ist `/dev/sda`, sonst Gerät angeben, z. B. `/dev/sdb`):

   ```bash
   ssh root@192.168.1.1
   sh /tmp/openwrt-extroot-setup.sh
   ```
3. Das Skript zeigt Hersteller, Modell und Größe des Sticks. Nur wenn das stimmt, `JA` eingeben; jede andere Eingabe bricht ohne Änderung ab.
4. Nach etwa einer Minute und dem automatischen Neustart erneut per SSH anmelden und prüfen:

   ```bash
   df -h /overlay
   block info
   ```

   `/overlay` muss jetzt auf `/dev/sda1` liegen und die Größe des Sticks zeigen. In LuCI ist das unter System → Mount Points zu sehen.

**Was das Skript tut**

1. Prüft root-Rechte und installiert fehlende Pakete: `block-mount`, `kmod-fs-ext4`, `e2fsprogs`, `kmod-usb-storage`, `fdisk` (mit `apk` ab 25.x, sonst `opkg`).
2. Bricht ab, wenn Extroot schon aktiv ist oder der Stick nach 15 s nicht erkannt wird.
3. Fragt nach Bestätigung, hängt den Stick aus, löscht die Partitionstabelle und legt eine ext4-Partition mit Label `extroot` an.
4. Trägt in `/etc/config/fstab` den Stick (per UUID) als `/overlay` ein und das alte Flash-Overlay als `/rwm`.
5. Kopiert das bisherige Overlay auf den Stick, prüft die Kopie und startet nach 10 s neu (Strg+C bricht ab).

**Hinweise**

- Die eduroam-Konfiguration aus Schritt 4 wird mit dem Overlay auf den Stick kopiert und bleibt erhalten.
- Ohne Stick bootet der Router mit dem alten Overlay aus dem Flash; Änderungen seit dem Extroot fehlen dann. Die eduroam-Verbindung aus Schritt 4 liegt auch im Flash und funktioniert weiter.
- Sticks können ausfallen: für den Dauerbetrieb einen Markenstick nehmen und Backups unter System → Backup anlegen. Achtung: Backups enthalten Ihren HSBI Benutzernamen und Passwort im Klartext!
- Hintergrund: [OpenWrt Wiki: Extroot configuration](https://openwrt.org/docs/guide-user/additional-software/extroot_configuration).

**Skript:** [openwrt-extroot-setup.sh](openwrt-extroot-setup.sh) (liegt als Datei neben dieser Anleitung)

## Hardware-Schalter

Der Schiebeschalter an der Seite meldet sich als `BTN_0` und kann per Skript belegt werden (z. B. VPN an/aus). Fragen Sie eine Ki Ihrer Wahl nach einer Anleitung.

## Router komplett zurücksetzen

Am Kursende oder vor der Weitergabe müssen **zwei** Speicher gelöscht werden: der USB-Stick (Extroot) und der interne Flash des Routers. Auf beiden liegen die Konfiguration, das Root-Passwort und das eduroam-Passwort im Klartext. Der Reset-Knopf allein genügt nicht, denn der Stick behält dabei seine Daten.

Der Stick wird am PC formatiert, der interne Speicher per SSH auf dem Router zurückgesetzt.

**1. Stick abziehen**

Router vom Strom trennen und den USB-Stick abziehen.

**2. USB-Stick am PC formatieren (Windows)**

Der Stick trägt ein Linux-Dateisystem (ext4). Windows zeigt ihn deshalb in der Regel nicht im Explorer an; formatiert wird über die Datenträgerverwaltung.

1. Stick in den PC stecken. Rechtsklick auf den Startknopf → **Datenträgerverwaltung**.
2. Den Stick in der unteren Liste suchen: Er ist als **Wechselmedium** gekennzeichnet, und die Größe passt zum Stick. **Genau prüfen, dass es nicht die Festplatte des Rechners ist.**
3. Rechtsklick auf die Partition des Sticks → **Volume löschen** → bestätigen. Der Bereich heißt danach „Nicht zugeordnet“.
4. Rechtsklick auf „Nicht zugeordnet“ → **Neues einfaches Volume**. Im Assistenten die volle Größe und den vorgeschlagenen Laufwerksbuchstaben übernehmen, als Dateisystem **exFAT** (oder FAT32) wählen.
5. Den Haken bei **Schnellformatierung durchführen** entfernen und den Assistenten abschließen. Ohne Schnellformatierung überschreibt Windows den gesamten Stick; das dauert je nach Größe und Geschwindigkeit des Sticks einige Minuten bis über eine halbe Stunde. Der Fortschritt steht in der Datenträgerverwaltung.
6. Wenn der Status „Fehlerfrei“ zeigt, den Stick über „Hardware sicher entfernen“ auswerfen.

Erscheint der Stick doch mit Laufwerksbuchstaben im Explorer, geht es kürzer: Rechtsklick auf das Laufwerk → **Formatieren**, Haken bei **Schnellformatierung** entfernen → **Starten**.

Mit gesetztem Haken dauert das Formatieren nur Sekunden. Der Stick erscheint dann leer, die alten Daten (auch das eduroam-Passwort) lassen sich mit Wiederherstellungsprogrammen aber noch auslesen. Bei Rückgabe oder Weitergabe deshalb immer ohne Schnellformatierung.

Unter Linux überschreibt `sudo dd if=/dev/zero of=/dev/sdX bs=1M status=progress` den ganzen Stick (Gerätenamen vorher mit `lsblk` prüfen), unter macOS das Festplattendienstprogramm mit **Löschen** und den Sicherheitsoptionen.

Der Stick ist danach ein normaler, leerer USB-Stick. Für eine neue Extroot-Einrichtung genügt Schritt 5, das Skript partitioniert und formatiert ihn selbst neu.

**3. Internen Speicher zurücksetzen**

1. Router **ohne Stick** einschalten und ca. 1 Minute warten. Er läuft jetzt mit dem internen Overlay, also mit dem Stand (und dem Root-Passwort) vom Zeitpunkt der Extroot-Einrichtung.
2. Per SSH anmelden und zurücksetzen:

   ```bash
   ssh root@192.168.1.1
   firstboot -y && reboot
   ```

Das löscht das gesamte interne Overlay: Konfiguration, Passwörter, WLAN- und eduroam-Einstellungen sowie nachinstallierte Pakete. Die SSH-Verbindung bricht ab, der Router startet neu.

**4. Ergebnis prüfen**

Nach ca. 2 Minuten ist der Router wieder im Auslieferungszustand des Images: Adresse `192.168.1.1`, Anmeldung als `root` ohne Passwort, WLAN aus.

- SSH meldet einen geänderten Host-Schlüssel, weil der Router neue Schlüssel erzeugt hat. Den alten Eintrag am PC entfernen: `ssh-keygen -R 192.168.1.1`.
- `uci show wireless | grep eduroam` gibt nichts aus, `cat /etc/config/fstab` enthält keinen Eintrag `extroot` mehr.
- In LuCI erscheint wieder der Hinweis, dass kein Passwort gesetzt ist.

**Hinweise**

- Gründlichere Variante für den internen Speicher: das Image wie in Schritt 2 mit deaktiviertem **Keep settings** (bzw. `sysupgrade -n`) neu flashen. Dabei wird auch die Firmware neu geschrieben und der Datenbereich neu angelegt.
- Ohne SSH-Zugang (Passwort vergessen): Router ohne Stick starten und den Reset-Knopf **10 s** halten; das entspricht `firstboot`.
- Wer ganz sichergehen will, ändert nach der Rückgabe zusätzlich das HSBI-Passwort.

## Fehlerbehebung und Wiederherstellung

Fehlkonfigurationen lassen sich per Reset oder Failsafe beheben; ein defektes Image dagegen nur per UART und TFTP.

| Problem | Lösung |
| --- | --- |
| Cudy-Oberfläche meldet „File is invalid“ | Prüfen, ob wirklich `openwrt-tr1200-transition-firmware.bin` (nicht das Sysupgrade-Image) gewählt wurde und das Gerät v1 ist. |
| `192.168.1.1` bzw. `192.168.10.1` nicht erreichbar | Kabel im LAN-Port? Rechner auf DHCP? Kabel neu stecken bzw. `ipconfig /renew`. |
| Ausgesperrt oder Netz verkonfiguriert | Reset-Knopf nach dem Booten **10 s** halten: setzt die OpenWrt-Konfiguration zurück. Mit Extroot siehe „Router komplett zurücksetzen“. |
| Konfiguration verhindert Booten | [Failsafe-Modus](https://openwrt.org/docs/guide-user/troubleshooting/failsafe_and_factory_reset): beim Booten Reset kurz drücken, wenn die LED schnell blinkt; dann per SSH auf 192.168.1.1, `firstboot && reboot`. |
| Defektes Image, kein Boot | Cudys TFTP-Recovery nimmt nur Original-Firmware. Wiederherstellung von OpenWrt nur per UART (115200 8N1, 3,3 V, Gehäuse öffnen) und TFTP mit einem `initramfs-kernel.bin`, siehe Wiki. |

## Quellen

- [OpenWrt Wiki: Cudy TR1200](https://openwrt.org/toh/cudy/tr1200) – Hardware, Installation, Debricking, UART
- [Cudy: OpenWrt Software Download](https://www.cudy.com/blogs/faq/openwrt-software-download) – Zwischenfirmware, Garantiehinweis
- [OpenWrt Firmware Selector](https://firmware-selector.openwrt.org/) – offizielle Images
- [OpenWrt Forum: Support für Cudy TR1200](https://forum.openwrt.org/t/openwrt-support-for-cudy-tr1200-mt7628/198787)
- [OpenWrt: Failsafe und Factory Reset](https://openwrt.org/docs/guide-user/troubleshooting/failsafe_and_factory_reset)
