import subprocess
from datetime import datetime, timezone

def run():
    technique_id = "T1552.001"
    name = "Unsecured Credentials: Credentials In Files"
    tactic = "Credential Access"
    timestamp = datetime.now(timezone.utc).isoformat()
    
    # Busca archivos .env o id_rsa en el directorio actual sin leer contenido privado real
    command = "find . -maxdepth 3 -name '*.env' -o -name 'id_rsa' 2>/dev/null"
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    return {
        "technique_id": technique_id,
        "name": name,
        "tactic": tactic,
        "timestamp": timestamp,
        "command_executed": command,
        "status": "executed",
        "evidence": "Executed recursive search for private keys (id_rsa) and environment files (.env)",
        "raw_log_event": f"SYSMON_PROCESS: image='/usr/bin/find' cmdline='{command}'"
    }