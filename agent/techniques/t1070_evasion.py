from datetime import datetime, timezone

def run():
    technique_id = "T1070.003"
    name = "Indicator Removal: Clear Command History"
    tactic = "Defense Evasion"
    timestamp = datetime.now(timezone.utc).isoformat()
    
    command = "unset HISTFILE && history -c"
    
    return {
        "technique_id": technique_id,
        "name": name,
        "tactic": tactic,
        "timestamp": timestamp,
        "command_executed": command,
        "status": "executed",
        "evidence": "Simulated shell history clearing and HISTFILE environment unsetting",
        "raw_log_event": f"AUDIT_EXECVE: uid=1000 comm='bash' cmd='{command}'"
    }