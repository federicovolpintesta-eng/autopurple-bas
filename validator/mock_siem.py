import json
import os
import random

RULES_PATH = os.path.join(os.path.dirname(__file__), "..", "rules_catalog", "mitre_rules.json")

# Estado inicial del SIEM simulado: por defecto detecta T1087.001, pero tiene ceguera en Persistencia y Credenciales
ACTIVE_SIEM_RULES = {
    "T1087.001": True,
    "T1053.003": False,
    "T1552.001": False
}

def load_rules_catalog():
    with open(RULES_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def toggle_rule(technique_id: str, enabled: bool):
    if technique_id in ACTIVE_SIEM_RULES:
        ACTIVE_SIEM_RULES[technique_id] = enabled
        return True
    return False

def get_active_rules():
    return ACTIVE_SIEM_RULES.copy()

def evaluate_detections(simulation_results: list):
    """
    Cruza cada ataque ejecutado por el agente contra las reglas activas del SIEM
    y calcula el Score de Cobertura Defensiva.
    """
    catalog = load_rules_catalog()
    evaluated = []
    detected_count = 0

    for item in simulation_results:
        tech_id = item["technique_id"]
        is_detected = ACTIVE_SIEM_RULES.get(tech_id, False)
        rule_info = catalog.get(tech_id, {})

        if is_detected:
            detected_count += 1
            detection_latency_sec = round(random.uniform(0.4, 2.1), 2)
            siem_status = "DETECTED"
            alert_id = f"WAZUH-ALERT-{random.randint(10000, 99999)}"
        else:
            detection_latency_sec = None
            siem_status = "MISSED"
            alert_id = None

        evaluated.append({
            **item,
            "siem_status": siem_status,
            "alert_id": alert_id,
            "detection_latency_sec": detection_latency_sec,
            "remediation": rule_info
        })

    total = len(simulation_results)
    coverage_score = round((detected_count / total) * 100, 1) if total > 0 else 0.0

    return {
        "summary": {
            "total_techniques": total,
            "detected": detected_count,
            "missed": total - detected_count,
            "coverage_score": coverage_score
        },
        "results": evaluated
    }