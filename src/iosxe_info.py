import requests
from requests.auth import HTTPBasicAuth
import json

# === Datos del Sandbox IOS XE ===
url = "https://10.10.20.48:443/restconf/data/ietf-interfaces:interfaces"
user = "developer"
password = "C1sco12345"

# Cabeceras RESTCONF
headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}

# Desactiva advertencias SSL (porque el certificado del sandbox es de prueba)
requests.packages.urllib3.disable_warnings()

print("📡 Conectando al router IOS XE...")
response = requests.get(url, auth=HTTPBasicAuth(user, password), headers=headers, verify=False)

# Procesa la respuesta
if response.status_code == 200:
    data = response.json()
    print("\n✅ Datos obtenidos correctamente:\n")
    print(json.dumps(data, indent=4))
else:
    print(f"\n❌ Error {response.status_code}: {response.text}")
