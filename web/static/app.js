let coverageChart = null;

document.addEventListener("DOMContentLoaded", () => {
    loadSystemStatus();
    document.getElementById("run-btn").addEventListener("click", runSimulation);
});

async function loadSystemStatus() {
    try {
        const res = await fetch("/api/status");
        const data = await res.json();
        const modeEl = document.getElementById("engine-mode");
        modeEl.textContent = data.mode === "LIVE_WAZUH" ? "● Wazuh SIEM Conectado" : "● Modo Sandbox SIEM";
        renderRulesControl(data.active_rules, data.catalog);
    } catch (err) {
        document.getElementById("engine-mode").textContent = "● Error de conexión";
        console.error(err);
    }
}

function renderRulesControl(activeRules, catalog) {
    const container = document.getElementById("rules-list");
    container.innerHTML = "";
    Object.keys(catalog).forEach(techId => {
        const rule = catalog[techId];
        const isChecked = activeRules[techId] ? "checked" : "";
        const div = document.createElement("div");
        div.className = "rule-item";
        div.innerHTML = `
            <div class="rule-meta">
                <strong>${techId} (Rule ID: ${rule.rule_id})</strong>
                <p>${rule.description}</p>
            </div>
            <label class="switch">
                <input type="checkbox" ${isChecked} onchange="toggleRule('${techId}', this.checked)">
                <span class="slider"></span>
            </label>
        `;
        container.appendChild(div);
    });
}

async function toggleRule(techniqueId, enabled) {
    await fetch("/api/rules/toggle", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ technique_id: techniqueId, enabled: enabled })
    });
}

async function runSimulation() {
    const btn = document.getElementById("run-btn");
    btn.disabled = true;
    btn.textContent = "⏳ Ejecutando vectores...";
    try {
        const res = await fetch("/api/simulate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({})
        });
        const report = await res.json();
        updateDashboard(report);
    } finally {
        btn.disabled = false;
        btn.textContent = "▶ Ejecutar Campaña MITRE";
    }
}

function updateDashboard(report) {
    const { summary, results } = report;
    document.getElementById("kpi-score").textContent = `${summary.coverage_score}%`;
    document.getElementById("kpi-total").textContent = summary.total_techniques;
    document.getElementById("kpi-detected").textContent = summary.detected;
    document.getElementById("kpi-missed").textContent = summary.missed;
    renderChart(summary.detected, summary.missed);
    renderResults(results);
}

function renderChart(detected, missed) {
    const ctx = document.getElementById("coverageChart").getContext("2d");
    if (coverageChart) coverageChart.destroy();
    coverageChart = new Chart(ctx, {
        type: "doughnut",
        data: {
            labels: ["Detectados por SIEM", "No Detectados (Brecha)"],
            datasets: [{
                data: [detected, missed],
                backgroundColor: ["#0B7A4B", "#C81E1E"],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: "bottom", labels: { color: "#16171A" } }
            }
        }
    });
}

function renderResults(results) {
    const container = document.getElementById("results-container");
    container.innerHTML = "";
    results.forEach((item, idx) => {
        const isMissed = item.siem_status === "MISSED";
        const statusLabel = isMissed
            ? "BRECHA DETECTADA (SIN ALERTA)"
            : `DETECTADO (${item.alert_id} en ${item.detection_latency_sec}s)`;

        const box = document.createElement("div");
        box.className = "result-box";
        box.innerHTML = `
            <div class="result-header">
                <div>
                    <strong>[${item.technique_id}] ${item.name}</strong>
                    <span style="color: #57585C; font-size: 0.82rem;"> • Táctica: ${item.tactic}</span>
                </div>
                <span class="status-badge status-${item.siem_status}">${statusLabel}</span>
            </div>
            <div class="telemetry-grid">
                <div>
                    <small style="color:#94a3b8;">Comando Simulado:</small>
                    <div class="code-block" id="cmd-${idx}"></div>
                </div>
                <div>
                    <small style="color:#94a3b8;">Telemetría / Log Generado:</small>
                    <div class="code-block" id="log-${idx}"></div>
                </div>
            </div>
        `;

        box.querySelector(`#cmd-${idx}`).textContent = item.command_executed;
        box.querySelector(`#log-${idx}`).textContent = item.raw_log_event;

        if (isMissed && item.remediation && item.remediation.wazuh_xml) {
            const remBox = document.createElement("div");
            remBox.className = "remediation-box";
            remBox.innerHTML = `
                <div class="remediation-title">
                    ⚠️ Acción Recomendada: Desplegar Regla de Detección en Wazuh (local_rules.xml)
                    <button class="copy-btn" id="btn-copy-${idx}">Copiar XML</button>
                </div>
                <pre id="rule-code-${idx}" class="code-block"></pre>
            `;
            remBox.querySelector(`#rule-code-${idx}`).textContent = item.remediation.wazuh_xml;

            const copyBtn = remBox.querySelector(`#btn-copy-${idx}`);
            copyBtn.addEventListener("click", () => {
                navigator.clipboard.writeText(item.remediation.wazuh_xml);
                copyBtn.textContent = "✓ Copiado";
                setTimeout(() => { copyBtn.textContent = "Copiar XML"; }, 2000);
            });

            box.appendChild(remBox);
        }

        container.appendChild(box);
    });
}
