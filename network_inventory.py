import requests
from requests.auth import HTTPBasicAuth
import json
import csv

# === Datos de los dispositivos del sandbox ===
devices = [
    {
        "name": "Catalyst8000v",
        "ip": "10.10.20.48",
        "username": "developer",
        "password": "C1sco12345"
    },
    {
        "name": "IOSXRv9K",
        "ip": "10.10.20.35",
        "username": "developer",
        "password": "C1sco12345"
    },
    {
        "name": "Nexus9K",
        "ip": "10.10.20.40",
        "username": "admin",
        "password": "RG!_Yw200"
    }
]

# Cabeceras RESTCONF (para IOS XE / XR)
headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}

requests.packages.urllib3.disable_warnings()

inventory = []  # aquí guardaremos los datos

for device in devices:
    print(f"\n🔗 Conectando a {device['name']} ({device['ip']}) ...")

    # --- Obtener Hostname ---
    try:
        url_hostname = f"https://{device['ip']}/restconf/data/Cisco-IOS-XE-native:native/hostname"
        r = requests.get(url_hostname, auth=HTTPBasicAuth(device['username'], device['password']),
                         headers=headers, verify=False, timeout=10)
        hostname = r.json().get("Cisco-IOS-XE-native:hostname", "N/A")
    except Exception as e:
        hostname = "Error"

    # --- Obtener Versión del IOS ---
    try:
        url_version = f"https://{device['ip']}/restconf/data/Cisco-IOS-XE-native:native/version"
        r = requests.get(url_version, auth=HTTPBasicAuth(device['username'], device['password']),
                         headers=headers, verify=False, timeout=10)
        version = r.json().get("Cisco-IOS-XE-native:version", "N/A")
    except Exception as e:
        version = "Error"

    # --- Obtener Interfaces ---
    try:
        url_interfaces = f"https://{device['ip']}/restconf/data/ietf-interfaces:interfaces"
        r = requests.get(url_interfaces, auth=HTTPBasicAuth(device['username'], device['password']),
                         headers=headers, verify=False, timeout=10)
        interfaces_data = r.json().get("ietf-interfaces:interfaces", {}).get("interface", [])
        interfaces = []
        for i in interfaces_data:
            if i.get("enabled"):
                ip = ""
                if "ietf-ip:ipv4" in i and "address" in i["ietf-ip:ipv4"]:
                    ip = i["ietf-ip:ipv4"]["address"][0].get("ip", "")
                interfaces.append({"name": i["name"], "ip": ip})
    except Exception as e:
        interfaces = []

    device_info = {
        "Device": device["name"],
        "Hostname": hostname,
        "Version": version,
        "Interfaces": interfaces
    }

    inventory.append(device_info)

    print(f"✅ {device['name']} completado")

# --- Guardar a archivo JSON ---
with open("network_inventory.json", "w") as f:
    json.dump(inventory, f, indent=4)

# --- Guardar a archivo CSV ---
with open("network_inventory.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Device", "Hostname", "Version", "Interface", "IP"])
    for d in inventory:
        for intf in d["Interfaces"]:
            writer.writerow([d["Device"], d["Hostname"], d["Version"], intf["name"], intf["ip"]])

print("\n📁 Inventario guardado como:")
print("   - network_inventory.json")
print("   - network_inventory.csv\n")
print("🚀 Proyecto completado con éxito!")
