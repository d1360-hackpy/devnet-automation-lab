import requests
from requests.auth import HTTPBasicAuth
import json

# === Datos del Sandbox ===
router = {
    "host": "10.10.20.48",
    "username": "developer",
    "password": "C1sco12345"
}

# Cabeceras RESTCONF
headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}

requests.packages.urllib3.disable_warnings()

# --- Datos de la nueva interfaz Loopback ---
loopback_number = 123
loopback_ip = "10.123.123.1"
loopback_mask = "255.255.255.0"

# Cuerpo JSON según modelo YANG
payload = {
    "ietf-interfaces:interface": {
        "name": f"Loopback{loopback_number}",
        "description": "Creada por API RESTCONF desde Python 🚀",
        "type": "iana-if-type:softwareLoopback",
        "enabled": True,
        "ietf-ip:ipv4": {
            "address": [
                {
                    "ip": loopback_ip,
                    "netmask": loopback_mask
                }
            ]
        },
        "ietf-ip:ipv6": {}
    }
}

url = f"https://{router['host']}/restconf/data/ietf-interfaces:interfaces/interface=Loopback{loopback_number}"

print(f"🚀 Creando Loopback{loopback_number} en {router['host']}...")

response = requests.put(
    url,
    data=json.dumps(payload),
    auth=HTTPBasicAuth(router["username"], router["password"]),
    headers=headers,
    verify=False
)

# Verificar resultado
if response.status_code in [200, 201, 204]:
    print(f"✅ Loopback{loopback_number} creada exitosamente.")
else:
    print(f"❌ Error {response.status_code}: {response.text}")
