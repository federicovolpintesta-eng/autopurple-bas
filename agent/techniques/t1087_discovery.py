import subprocess
import time
from datetime import datetime, timezone

def run():
    technique_id = "T1087.001"
    name = "Local Account Discovery"
    tactic = "Discovery"
    timestamp = datetime.now(timezone.utc).isoformat()
    
    # Ejecuta un comando real de enumeración de usuarios del sistema
    command = "cat /etc/passwd | grep -E '/bin/(bash|sh|zsh)'"
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    users_found = len(result.stdout.strip().splitlines())
    
    return {
        "technique_id": technique_id,
        "name": name,
        "tactic": tactic,
        "timestamp": timestamp,
        "command_executed": command,
        "status": "executed",
        "evidence": f"Enumerated {users_found} interactive shell accounts from /etc/passwd",
        "raw_log_event": f"AUDIT_EXECVE: uid=0 comm='cat' args='/etc/passwd' cmd='{command}'"
    }