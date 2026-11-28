#!/usr/bin/env python3
"""
calculate_and_report_fmea.py
----------------------------
Script deterministico per l'infrastruttura FMEA-Lite Evoluto (AIAG-VDA Standard) di Marcus.
Ricalcola gli RPN iniziali e residui, applica la Regola Override Severità, aggiorna `dfmea.yaml`
e genera un report esecutivo in Markdown `FMEA_EXECUTIVE_REPORT.md`.
"""

import sys
import os
import re
from datetime import datetime
try:
    import yaml
except ImportError:
    print("[ERROR] PyYAML non trovato. Installare con `pip install pyyaml` o `apt install python3-yaml`")
    sys.exit(1)

FMEA_DIR = os.path.dirname(os.path.abspath(__file__))
DFMEA_PATH = os.path.join(FMEA_DIR, "dfmea.yaml")
REPORT_PATH = os.path.join(FMEA_DIR, "FMEA_EXECUTIVE_REPORT.md")

def calculate_rpn(severity, occurrence, detection):
    return int(severity) * int(occurrence) * int(detection)

def determine_risk_level(s_init, s_res, rpn_res):
    # REGOLA OVERRIDE SEVERITÀ: Qualsiasi guasto con S_init >= 9 o S_res >= 9 -> REVISION_MANDATORY
    if s_init >= 9 or s_res >= 9:
        return "REVISION_MANDATORY"
    elif rpn_res <= 50:
        return "LOW"
    elif rpn_res <= 199:
        return "MEDIUM"
    elif rpn_res <= 349:
        return "HIGH"
    else:
        return "CRITICAL"

def process_fmea():
    if not os.path.exists(DFMEA_PATH):
        print(f"[ERROR] Impossibile trovare il file DFMEA: {DFMEA_PATH}")
        sys.exit(1)

    with open(DFMEA_PATH, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    if not isinstance(data, list):
        print("[ERROR] Il file dfmea.yaml deve contenere una lista YAML di Failure Mode.")
        sys.exit(1)

    stats = {
        "total": len(data),
        "subsystems": {},
        "risk_levels": {"LOW": 0, "MEDIUM": 0, "HIGH": 0, "CRITICAL": 0, "REVISION_MANDATORY": 0},
        "classifications": {"SAFETY": 0, "HW_DAMAGE": 0, "MISSION_CRITICAL": 0, "PERFORMANCE": 0},
        "mitigation_status": {"OPEN": 0, "IN_PROGRESS": 0, "MITIGATED": 0, "CLOSED": 0}
    }

    processed_entries = []

    for entry in data:
        entry_id = entry.get("id", "UNKNOWN")
        subsys = entry.get("subsystem", "General")
        classification = entry.get("classification", "PERFORMANCE")
        status = entry.get("mitigation_status", "OPEN")

        stats["subsystems"][subsys] = stats["subsystems"].get(subsys, 0) + 1
        stats["classifications"][classification] = stats["classifications"].get(classification, 0) + 1
        stats["mitigation_status"][status] = stats["mitigation_status"].get(status, 0) + 1

        # Ricalcolo RPN Iniziale
        init = entry.get("initial_scoring", {})
        s_init = int(init.get("severity", 1))
        o_init = int(init.get("occurrence", 1))
        d_init = int(init.get("detection", 1))
        rpn_init = calculate_rpn(s_init, o_init, d_init)
        init["rpn"] = rpn_init
        entry["initial_scoring"] = init

        # Ricalcolo RPN Residuo
        res = entry.get("residual_scoring", {})
        s_res = int(res.get("severity", 1))
        o_res = int(res.get("occurrence", 1))
        d_res = int(res.get("detection", 1))
        rpn_res = calculate_rpn(s_res, o_res, d_res)
        res["rpn"] = rpn_res
        entry["residual_scoring"] = res

        # Determinazione Livello di Rischio con Override Severità
        risk = determine_risk_level(s_init, s_res, rpn_res)
        entry["risk_level"] = risk
        stats["risk_levels"][risk] = stats["risk_levels"].get(risk, 0) + 1

        # Rilevamento automatico / persistenza del test file di verifica
        if not entry.get("verification_test_file"):
            search_text = f"{entry.get('verification_method', '')} {entry.get('detection_controls', '')} {entry.get('recommended_action', '')}"
            test_match = re.search(r'((?:tests|scripts)/[a-zA-Z0-9_\-]+\.py)', search_text)
            if test_match:
                entry["verification_test_file"] = test_match.group(1)

        # Gestione History
        history = entry.get("history", [])
        if not history:
            history.append({
                "date": datetime.now().strftime("%Y-%m-%d"),
                "change": "Inizializzazione voce DFMEA",
                "rpn_old": None,
                "rpn_new": rpn_res
            })
        entry["history"] = history

        processed_entries.append(entry)

    # Scrittura DB YAML aggiornato
    with open(DFMEA_PATH, "w", encoding="utf-8") as f:
        yaml.dump(processed_entries, f, sort_keys=False, allow_unicode=True, indent=2)

    # Generazione Report Markdown
    generate_markdown_report(processed_entries, stats)
    print(f"[SUCCESS] Processati {stats['total']} Failure Mode. Database DFMEA e Report Esecutivo aggiornati.")

def generate_markdown_report(entries, stats):
    sorted_entries = sorted(entries, key=lambda x: x["residual_scoring"]["rpn"], reverse=True)

    report_content = f"""# 📊 Report Esecutivo DFMEA - Marcus AI Robot Platform
**Data Generazione:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Metodologia:** AIAG-VDA FMEA Standard con Regola Override Severità ($S \\ge 9 \\implies$ REVISION_MANDATORY)

---

## 📈 Sintesi Statistica Rischio

| Metrica | Valore | Note / Impatto |
| :--- | :---: | :--- |
| **Totale Modalità di Guasto (FM)** | **{stats['total']}** | Copertura integrata dei sottosistemi Marcus |
| **🟢 Risk Level LOW** | **{stats['risk_levels']['LOW']}** | $RPN_{{res}} \\le 50$ (Sotto controllo) |
| **🟡 Risk Level MEDIUM** | **{stats['risk_levels']['MEDIUM']}** | $51 \\le RPN_{{res}} \\le 199$ (Monitoraggio attivo) |
| **🟠 Risk Level HIGH** | **{stats['risk_levels']['HIGH']}** | $200 \\le RPN_{{res}} \\le 349$ (Mitigazione obbligatoria) |
| **🔴 Risk Level CRITICAL** | **{stats['risk_levels']['CRITICAL']}** | $RPN_{{res}} \\ge 350$ (Blocco rilasci) |
| **🚨 REVISION_MANDATORY** | **{stats['risk_levels']['REVISION_MANDATORY']}** | **Override Severità ($S \\ge 9$)** - Massima Priorità Ingegneristica |

### Ripartizione per Sottosistema:
"""
    for sub, count in stats['subsystems'].items():
        report_content += f"- **{sub}:** {count} failure modes\n"

    report_content += """\n---

## 🚨 Modalità di Guasto ad Alta Priorità (REVISION_MANDATORY / HIGH / CRITICAL)

| ID FM | Sottosistema | Componente | Modo di Guasto | S_init ➔ S_res | RPN_init ➔ RPN_res | Livello Rischio | Stato Mitigazione | Test File Mitigazione | ECO Ref |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
"""

    high_priority = [e for e in sorted_entries if e["risk_level"] in ["REVISION_MANDATORY", "CRITICAL", "HIGH"]]
    for e in high_priority:
        eco = f"[`{e['eco_ref']}`]({e['eco_ref']})" if e.get('eco_ref') else "N/A"
        test_file = f"`{e['verification_test_file']}`" if e.get('verification_test_file') else "N/A"
        report_content += f"| **{e['id']}** | {e['subsystem']} | `{e['component']}` | {e['failure_mode']} | {e['initial_scoring']['severity']} ➔ {e['residual_scoring']['severity']} | {e['initial_scoring']['rpn']} ➔ **{e['residual_scoring']['rpn']}** | `{e['risk_level']}` | `{e['mitigation_status']}` | {test_file} | {eco} |\n"

    mech_entries = [
        e for e in sorted_entries
        if e.get("subsystem") == "Mechanical/CAD-3D" or str(e.get("id", "")).startswith("FM-MECH-")
    ]
    if mech_entries:
        mech_open = sum(1 for e in mech_entries if e.get("mitigation_status") == "OPEN")
        mech_mit = sum(1 for e in mech_entries if e.get("mitigation_status") == "MITIGATED")
        mech_closed = sum(1 for e in mech_entries if e.get("mitigation_status") == "CLOSED")
        mech_rev = sum(1 for e in mech_entries if e.get("risk_level") == "REVISION_MANDATORY")
        mech_med = sum(1 for e in mech_entries if e.get("risk_level") == "MEDIUM")
        mech_low = sum(1 for e in mech_entries if e.get("risk_level") == "LOW")
        report_content += f"""\n---

## 🔩 Sezione Dedicata: Parti Meccaniche, Modelli Solidi 3D & Componenti Hardware (`Mechanical/CAD-3D`)

Analisi DFMEA dedicata ai modelli CAD SolidCraft V2 (`63` parti `.sc`, `321` occorrenze), alla stampabilità su **Elegoo Centauri Carbon + Canvas**, alle tolleranze viteria/inserti e agli inviluppi dei componenti hardware di bordo (rif. [`docs/specs/SPEC-08_mechanical_cad_and_hardware.md`](../docs/specs/SPEC-08_mechanical_cad_and_hardware.md)).

| Totale FM Meccanica | `REVISION_MANDATORY` | `MEDIUM` | `LOW` | `OPEN` | `MITIGATED` | `CLOSED` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **{len(mech_entries)}** | **{mech_rev}** | **{mech_med}** | **{mech_low}** | **{mech_open}** | **{mech_mit}** | **{mech_closed}** |

| ID FM | Componente | Modo di Guasto | S_res | O_res | D_res | RPN Init ➔ Res | Livello Rischio | Stato | Azione Raccomandata | ECO / Lesson Ref |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
"""
        for e in mech_entries:
            eco = f"[`{e['eco_ref']}`](../{e['eco_ref']})" if e.get('eco_ref') else "N/A"
            lesson = f"[`{e['lesson_ref']}`](../{e['lesson_ref']})" if e.get('lesson_ref') else "N/A"
            refs = f"{eco}<br/>{lesson}"
            rec_act = str(e.get("recommended_action", "")).replace("|", "/")
            fm_txt = str(e.get("failure_mode", "")).replace("|", "/")
            report_content += (
                f"| **{e['id']}** | `{e['component']}` | {fm_txt} | "
                f"{e['residual_scoring']['severity']} | {e['residual_scoring']['occurrence']} | {e['residual_scoring']['detection']} | "
                f"{e['initial_scoring']['rpn']} ➔ **{e['residual_scoring']['rpn']}** | "
                f"`{e['risk_level']}` | `{e['mitigation_status']}` | {rec_act} | {refs} |\n"
            )

    report_content += """\n---

## 📋 Registro Completo Failure Modes (Ordinato per RPN Residuo Decrescente)

| ID FM | Sottosistema | Componente | Modo di Guasto | S_res | O_res | D_res | RPN Residuo | Livello Rischio | Stato | Test File Mitigazione | Lesson Ref |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
"""

    for e in sorted_entries:
        lesson = f"[`{e['lesson_ref']}`]({e['lesson_ref']})" if e.get('lesson_ref') else "N/A"
        test_file = f"`{e['verification_test_file']}`" if e.get('verification_test_file') else "N/A"
        report_content += f"| **{e['id']}** | {e['subsystem']} | `{e['component']}` | {e['failure_mode']} | {e['residual_scoring']['severity']} | {e['residual_scoring']['occurrence']} | {e['residual_scoring']['detection']} | **{e['residual_scoring']['rpn']}** | `{e['risk_level']}` | `{e['mitigation_status']}` | {test_file} | {lesson} |\n"

    report_content += """\n---

## 🔒 Protocollo Anti-Regressione & Regola Operativa per lo Sviluppatore AI

Per ogni futura modifica al codice di Marcus, l'agente di sviluppo DEVE attenersi al seguente ciclo ad anello chiuso:
1. **Consultazione DFMEA:** Prima di modificare un nodo ROS 2 o uno script, ispezionare `fmea/dfmea.yaml` per individuare i guasti correlati.
2. **Aggiornamento o Creazione Entry:** Se la modifica introduce un nuovo potenziale guasto o ne mitiga uno esistente, aggiornare il punteggio `residual_scoring` ed aggiungere un elemento in `history`.
3. **Esecuzione Test di Mitigazione:** Eseguire la suite di test specificata in `verification_test_file` e nella [Master Test Matrix](/docs/testing/TEST_REVERIFICATION_MATRIX.md) per validare la mitigazione.
4. **Esecuzione Ricalcolo:** Eseguire `python fmea/calculate_and_report_fmea.py` per sincronizzare RPN e report esecutivo.
5. **Verifica Override:** Assicurarsi che nessuna voce con $S \ge 9$ rimanga con `mitigation_status: OPEN` senza una misura di contenimento architetturale testata e registrata nel corrispondente file ECO under `docs/ecos/`.
"""

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report_content)

if __name__ == "__main__":
    process_fmea()
