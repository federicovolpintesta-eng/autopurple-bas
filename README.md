# 🛡️ AutoPurple BAS — Plataforma de Simulación de Brechas y Validación Continua SIEM

**AutoPurple BAS** es una herramienta de ingeniería de seguridad Purple Team diseñada para automatizar la ejecución controlada de tácticas de adversarios (**MITRE ATT&CK**) y validar en tiempo real si los controles defensivos (**Wazuh SIEM**) generan las alertas correspondientes.

🔗 **Live Demo:** [https://autopurple-bas.onrender.com/](https://autopurple-bas.onrender.com/)

---

## 🎯 Problema que resuelve en un SOC

En muchos equipos de seguridad, las reglas de detección se escriben una vez y nunca se prueban hasta que ocurre un incidente real. **AutoPurple BAS** automatiza la validación continua de detecciones:

1. Ejecuta simulaciones seguras e inocuas de técnicas reales de ataque dejando rastro auténtico en logs y procesos.
2. Consulta el estado de detección del SIEM y calcula el **Score de Cobertura Defensiva (%)**.
3. Identifica puntos ciegos (*Detection Gaps*) y entrega la regla exacta en formato **Wazuh XML** lista para desplegar.

---

## 🏗️ Arquitectura del Sistema

```mermaid
flowchart LR
    A[Agente Simulador<br/>MITRE ATT&CK Labs] --> B[Validador SIEM / API<br/>Wazuh REST / Sandbox]
    B --> C[Dashboard Web SOC<br/>FastAPI + Chart.js]
    B --> D[Catálogo de Reglas<br/>Wazuh XML Remediation]
```

---

## ⚔️ Cobertura MITRE ATT&CK Implementada

| ID Técnica | Táctica | Descripción de la Simulación | Regla Wazuh |
| :--- | :--- | :--- | :--- |
| **T1087.001** | Discovery | Enumeración de cuentas interactivas locales en `/etc/passwd` | `100101` |
| **T1053.003** | Persistence | Creación simulada de tarea programada maliciosa en `/etc/cron.d/` | `100102` |
| **T1552.001** | Credential Access | Búsqueda recursiva de claves SSH (`id_rsa`) y archivos `.env` | `100103` |
| **T1070.003** | Defense Evasion | Limpieza de historial de terminal (`history -c` / `unset HISTFILE`) | `100104` |
| **T1048.003** | Exfiltration | Consultas DNS de alta entropía simulando exfiltración por túnel DNS | `100105` |

---

## 🛠️ Stack Tecnológico

* **Backend:** Python 3, FastAPI, Uvicorn, Pydantic
* **Frontend:** HTML5, CSS3, Vanilla JavaScript, Chart.js
* **Integración SIEM:** Wazuh REST API (autenticación JWT) + Motor Sandbox integrado
* **Infraestructura:** Docker, Render Cloud

---

## 🚀 Despliegue Local o con Docker

### Ejecución con Python

```bash
git clone https://github.com/federicovolpintesta-eng/autopurple-bas.git
cd autopurple-bas
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn web.app:app --reload
```

### Ejecución con Docker

```bash
docker build -t autopurple-bas .
docker run -p 8000:8000 autopurple-bas
```

### Conexión a Wazuh SIEM Real (Opcional)

Para conectar el validador contra una instancia activa de Wazuh Manager, define las siguientes variables de entorno antes de iniciar:

```bash
export WAZUH_API_URL="https://tu-servidor-wazuh:55000"
export WAZUH_API_USER="wazuh-wui"
export WAZUH_API_PASSWORD="tu_password"
```
