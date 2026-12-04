import time

import requests


URL = "http://ulno-oldplex04.hsbi01.ulno.mesh:18081/warehouse/temp"

temperature = 20.0
step = 0.5

print(f"Sending readings to {URL}. Press Ctrl+C to stop.")

try:
    while True:
        temperature += step

        if temperature >= 30.0:
            temperature = 30.0
            step = -0.5
        elif temperature <= 10.0:
            temperature = 10.0
            step = 0.5

        payload = {
            "source": "python-sender",
            "temp": temperature,
            "hvac": "off",
        }

        try:
            response = requests.post(URL, json=payload, timeout=(3, 5))
            response.raise_for_status()
            print(
                f"Sent {temperature:.1f} C; "
                f"HTTP {response.status_code}: {response.text}"
            )
        except requests.RequestException as error:
            print(f"Request failed ({type(error).__name__}): {error}")

        time.sleep(2)

except KeyboardInterrupt:
    print("\nSender stopped.")