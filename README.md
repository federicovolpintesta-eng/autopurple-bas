# 🛡️ AutoPurple BAS — Plataforma de Simulación de Brechas y Validación Continua SIEM

**AutoPurple BAS** es una herramienta de ingeniería de seguridad Purple Team diseñada para automatizar la ejecución controlada de tácticas de adversarios (**MITRE ATT&CK**) y validar en tiempo real si los controles defensivos (**Wazuh SIEM**) generan las alertas correspondientes.

🔗 **Live Demo:** *(Pega aquí tu URL de Render una vez desplegado)*

---

## 🎯 Problema que resuelve en un SOC
En muchos equipos de seguridad, las reglas de detección se escriben una vez y nunca se prueban hasta que ocurre un incidente real. **AutoPurple BAS** automatiza la validación continua de detecciones:
1. Ejecuta simulaciones seguras e inocuas de técnicas reales de ataque dejando rastro auténtico en logs y procesos.
2. Consulta el estado de detección del SIEM y calcula el **Score de Cobertura Defensiva (%)**.
3. Identifica puntos ciegos (*Detection Gaps*) y entrega la regla exacta en formato **Wazuh XML** lista para desplegar.

---

## 🏗️ Arquitectura del Sistema

```text
+-----------------------+       +-------------------------+       +-----------------------+
|   Agente Simulador    | ----> |   Validador SIEM / API  | ----> |   Dashboard Web SOC   |
|  (MITRE ATT&CK Labs)  |       |  (Wazuh REST / Sandbox) |       |  (FastAPI + Chart.js) |
+-----------------------+       +-------------------------+       +-----------------------+
                                             |
                                             v
                                +-------------------------+
                                |   Catálogo de Reglas    |
                                |  (Wazuh XML Remediation)|
                                +-------------------------+