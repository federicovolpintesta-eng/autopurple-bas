import json
import os
import random

CATALOG_PATH = os.path.join(os.path.dirname(__file__), "..", "rules_catalog", "mitre_rules.json")

ACTIVE_RULES = {
    "T1087.001": True,
    "T1053.003": False,
    "T1552.001": True,
    "T1070.003": False,
    "T1048.003": False
}

def load_rules_catalog():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def get_active_rules():
    return ACTIVE_RULES

def toggle_rule(technique_id: str, enabled: bool) -> bool:
    if technique_id in ACTIVE_RULES:
        ACTIVE_RULES[technique_id] = enabled
        return True
    return False

def evaluate_detections(simulation_results: list) -> dict:
    catalog = load_rules_catalog()
    evaluated = []
    detected_count = 0

    for item in simulation_results:
        tech_id = item["technique_id"]
        is_detected = ACTIVE_RULES.get(tech_id, False)
        rule_info = catalog.get(tech_id, {})

        if is_detected:
            detected_count += 1
            evaluated.append({
                **item,
                "siem_status": "DETECTED",
                "alert_id": f"WAZUH-ALERT-{random.randint(10000, 99999)}",
                "detection_latency_sec": round(random.uniform(0.4, 1.8), 2),
                "remediation": None
            })
        else:
            evaluated.append({
                **item,
                "siem_status": "MISSED",
                "alert_id": None,
                "detection_latency_sec": None,
                "remediation": {
                    "rule_id": rule_info.get("rule_id"),
                    "description": rule_info.get("description"),
                    "wazuh_xml": rule_info.get("wazuh_xml")
                }
            })

    total = len(evaluated)
    score = round((detected_count / total) * 100) if total > 0 else 0

    return {
        "summary": {
            "total_techniques": total,
            "detected": detected_count,
            "missed": total - detected_count,
            "coverage_score": score
        },
        "results": evaluated
    }
