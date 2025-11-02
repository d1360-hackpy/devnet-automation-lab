import requests
from requests.auth import HTTPBasicAuth
import json
import threading

# === Datos de los dispositivos del sandbox ===
devices = [
    {"name": "Catalyst8000v", "ip": "10.10.20.48", "user": "developer", "pass": "C1sco12345"},
    {"name": "IOSXRv9K", "ip": "10.10.20.35", "user": "developer", "pass": "C1sco12345"},
    {"name": "Nexus9K", "ip": "10.10.20.40", "user": "admin", "pass": "RG!_Yw200"}
]

headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}

requests.packages.urllib3.disable_warnings()

# === Función que configura cada router ===
def configure_router(device, loopback_number, ip_addr):
    print(f"🚀 Iniciando configuración en {device['name']} ({device['ip']})...")
    url = f"https://{device['ip']}/restconf/data/ietf-interfaces:interfaces/interface=Loopback{loopback_number}"

    payload = {
        "ietf-interfaces:interface": {
            "name": f"Loopback{loopback_number}",
            "description": f"Loopback creada por Python en {device['name']}",
            "type": "iana-if-type:softwareLoopback",
            "enabled": True,
            "ietf-ip:ipv4": {
                "address": [{"ip": ip_addr, "netmask": "255.255.255.0"}]
            },
            "ietf-ip:ipv6": {}
        }
    }

    try:
        r = requests.put(url,
                         auth=HTTPBasicAuth(device["user"], device["pass"]),
                         headers=headers,
                         data=json.dumps(payload),
                         verify=False,
                         timeout=10)
        if r.status_code in [200, 201, 204]:
            print(f"✅ {device['name']}: Loopback{loopback_number} creada correctamente.")
        else:
            print(f"⚠️ {device['name']}: Error {r.status_code} → {r.text[:100]}")
    except Exception as e:
        print(f"❌ {device['name']}: Error de conexión → {e}")

# === Crear threads para ejecutar en paralelo ===
threads = []
loop_number = 200

for i, device in enumerate(devices):
    ip_base = f"10.200.{i}.1"  # cada router recibe una IP diferente
    t = threading.Thread(target=configure_router, args=(device, loop_number, ip_base))
    threads.append(t)
    t.start()

# Esperar que todos terminen
for t in threads:
    t.join()

print("\n🎯 Configuración completada en todos los routers.")
