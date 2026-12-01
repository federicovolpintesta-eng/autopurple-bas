import time
from agent.techniques import (
    t1087_discovery,
    t1053_persistence,
    t1552_credentials,
    t1070_evasion,
    t1048_exfiltration
)

AVAILABLE_TECHNIQUES = {
    "T1087.001": t1087_discovery.run,
    "T1053.003": t1053_persistence.run,
    "T1552.001": t1552_credentials.run,
    "T1070.003": t1070_evasion.run,
    "T1048.003": t1048_exfiltration.run,
}

def execute_simulation(selected_ids=None):
    if not selected_ids:
        selected_ids = list(AVAILABLE_TECHNIQUES.keys())
        
    results = []
    for tech_id in selected_ids:
        if tech_id in AVAILABLE_TECHNIQUES:
            start_time = time.time()
            outcome = AVAILABLE_TECHNIQUES[tech_id]()
            outcome["execution_time_ms"] = round((time.time() - start_time) * 1000, 2)
            results.append(outcome)
            
    return results