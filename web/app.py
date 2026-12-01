from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional
import os

from agent.runner import execute_simulation
from validator.mock_siem import evaluate_detections, toggle_rule, get_active_rules, load_rules_catalog
from validator.wazuh_client import WazuhConnector

app = FastAPI(
    title="AutoPurple BAS - Breach & Attack Simulation",
    description="Plataforma de validación continua de controles defensivos basada en MITRE ATT&CK",
    version="1.0.0"
)

static_dir = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

class SimulationRequest(BaseModel):
    techniques: Optional[List[str]] = None

class RuleToggleRequest(BaseModel):
    technique_id: str
    enabled: bool

@app.get("/")
def serve_dashboard():
    return FileResponse(os.path.join(static_dir, "index.html"))

@app.get("/api/status")
def get_system_status():
    wazuh = WazuhConnector()
    wazuh_alive = wazuh.authenticate()
    return {
        "mode": "LIVE_WAZUH" if wazuh_alive else "SANDBOX_SIMULATOR",
        "active_rules": get_active_rules(),
        "catalog": load_rules_catalog()
    }

@app.post("/api/simulate")
def run_bas_campaign(req: SimulationRequest):
    raw_results = execute_simulation(req.techniques)
    report = evaluate_detections(raw_results)
    return report

@app.post("/api/rules/toggle")
def update_siem_rule(req: RuleToggleRequest):
    success = toggle_rule(req.technique_id, req.enabled)
    if not success:
        raise HTTPException(status_code=404, detail="Técnica MITRE no encontrada")
    return {"status": "updated", "active_rules": get_active_rules()}