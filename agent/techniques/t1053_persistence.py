import os
import tempfile
from datetime import datetime, timezone

def run():
    technique_id = "T1053.003"
    name = "Scheduled Task/Job: Cron Persistence"
    tactic = "Persistence"
    timestamp = datetime.now(timezone.utc).isoformat()
    
    # Simulación segura en carpeta temporal simulando escritura en /etc/cron.d/
    simulated_cron_path = os.path.join(tempfile.gettempdir(), "simulated_etc_cron_d_backdoor")
    payload = "*/5 * * * * root /tmp/.hidden_beacon.sh\n"
    
    with open(simulated_cron_path, "w") as f:
        f.write(payload)
        
    # Limpiamos inmediatamente para mantener el sistema limpio tras generar el evento
    os.remove(simulated_cron_path)
    
    return {
        "technique_id": technique_id,
        "name": name,
        "tactic": tactic,
        "timestamp": timestamp,
        "command_executed": f"echo '{payload.strip()}' > /etc/cron.d/backdoor",
        "status": "executed",
        "evidence": "Simulated unauthorized cron job creation and cleanup",
        "raw_log_event": "FIM_ALERT: file_added path='/etc/cron.d/backdoor' content='*/5 * * * * root /tmp/.hidden_beacon.sh'"
    }