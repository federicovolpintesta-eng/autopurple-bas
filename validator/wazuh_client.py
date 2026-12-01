import os
import requests
import urllib3

# Desactiva advertencias de certificados autofirmados comunes en labs de Wazuh
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class WazuhConnector:
    def __init__(self):
        self.host = os.getenv("WAZUH_API_URL", "https://localhost:55000")
        self.user = os.getenv("WAZUH_API_USER", "wazuh-wui")
        self.password = os.getenv("WAZUH_API_PASSWORD", "")
        self.token = None

    def authenticate(self):
        """Obtiene el JWT token de la API de Wazuh."""
        if not self.password:
            return False
        url = f"{self.host}/security/user/authenticate"
        try:
            response = requests.post(url, auth=(self.user, self.password), verify=False, timeout=5)
            if response.status_code == 200:
                self.token = response.json()["data"]["token"]
                return True
        except requests.RequestException:
            return False
        return False

    def check_rule_exists(self, rule_id: str):
        """Consulta si una regla específica está cargada y activa en el Manager de Wazuh."""
        if not self.token and not self.authenticate():
            return {"connected": False, "reason": "Wazuh API no accesible (ejecutando en modo Sandbox)"}
        
        headers = {"Authorization": f"Bearer {self.token}"}
        url = f"{self.host}/rules?rule_ids={rule_id}"
        try:
            res = requests.get(url, headers=headers, verify=False, timeout=5)
            data = res.json()
            items = data.get("data", {}).get("affected_items", [])
            return {"connected": True, "rule_active": len(items) > 0}
        except requests.RequestException as e:
            return {"connected": False, "reason": str(e)}