#!/bin/bash
# =============================================================================
# SYNC MARCUS - Script di sincronizzazione bidirezionale (PC <-> Raspberry Pi)
# Versione: 3.0 - SSH ControlMaster (una sola autenticazione)
# =============================================================================
# PROBLEMA RISOLTO: Versioni precedenti aprivano 4-5 connessioni SSH separate,
# ognuna richiedeva la password. Ora si usa SSH ControlMaster per multiplexare
# tutte le connessioni su un unico tunnel autenticato.
# =============================================================================

set -e  # Esci subito in caso di errore

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

TARGET_HOST="robopy@marcus"
TARGET_DIR="/mnt/ssd/robopy_controller_host"

# --- Configurazione SSH ---
# In WSL o Linux puro, usiamo il native ssh di Linux che supporta ControlMaster.
# Usiamo ssh.exe solo se siamo in Windows Cmd/PowerShell (non-WSL).
if [ -n "$COMSPEC" ] && ! grep -qE "(Microsoft|WSL)" /proc/version 2>/dev/null; then
    echo "🪟 Ambiente Windows Cmd/PowerShell rilevato: uso ssh.exe (senza ControlMaster)"
    SSH_CMD="ssh.exe"
    RSYNC_SSH="ssh.exe"
else
    CTRL_SOCK="/tmp/ssh_ctrl_marcus_sync"
    SSH_OPTS="-o BatchMode=yes -o ControlMaster=auto -o ControlPath=${CTRL_SOCK} -o ControlPersist=60 -o ConnectTimeout=10"
    SSH_CMD="ssh ${SSH_OPTS}"
    RSYNC_SSH="ssh ${SSH_OPTS}"
fi

echo "=============================================="
echo " 🤖 SYNC MARCUS - Avvio sincronizzazione"
echo "=============================================="

# --- Pre-connessione: apre il master SSH (unica autenticazione) ---
echo "🔑 Apertura connessione SSH master (potrebbe richiedere la password)..."
${SSH_CMD} -n ${TARGET_HOST} "echo '✅ Connessione SSH stabilita con successo'" || {
    echo "❌ ERRORE: Impossibile connettersi a ${TARGET_HOST}"
    exit 1
}

# --- STEP 1: BACK-SYNC (ROBOT -> PC) ---
echo ""
echo "📥 [1/4] Back-Sync: Recupero aggiornamenti dal Robot (Anti-Flattening Guard)..."

# Recupera skill generate/aggiornate sul robot
rsync -auvz --progress -e "${RSYNC_SSH}" \
    --exclude='__pycache__/' --exclude='*.pyc' \
    ${TARGET_HOST}:${TARGET_DIR}/robopy_controller/robot_ai/skills/ \
    ./robopy_controller/robot_ai/skills/ 2>/dev/null || echo "  ⚠️  Cartella skills/ non trovata sul robot, skip."

# Recupera documentazione aggiornata dal robot (lezioni, ECO, schede)
rsync -auvz --progress -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:${TARGET_DIR}/docs/ \
    ./docs/ 2>/dev/null || echo "  ⚠️  Cartella docs/ non trovata sul robot, skip."

# Recupera database FMEA e report esecutivo aggiornati dal robot
rsync -auvz --progress -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:${TARGET_DIR}/fmea/ \
    ./fmea/ 2>/dev/null || echo "  ⚠️  Cartella fmea/ non trovata sul robot, skip."

# Recupera logs aggiornati (incluso continuous_improvements.md dal path runtime /home/robopy/robopy/logs/)
rsync -auvz -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:${TARGET_DIR}/robopy_controller/logs/ \
    ./robopy_controller/logs/ 2>/dev/null || echo "  ⚠️  Cartella logs/ non trovata sul robot, skip."

rsync -auvz -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:/home/robopy/robopy/logs/continuous_improvements.md \
    ./robopy_controller/logs/continuous_improvements.md 2>/dev/null || echo "  ⚠️  continuous_improvements.md non trovato in /home/robopy/robopy/logs/, skip."

rsync -auvz -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:${TARGET_DIR}/docs/evolution/ \
    ./docs/evolution/ 2>/dev/null || echo "  ⚠️  Cartella docs/evolution/ non trovata sul robot, skip."

# Recupera WORKSPACE_STATE, ECO.md, files_topic e .env aggiornati dal robot
rsync -auvz -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:${TARGET_DIR}/WORKSPACE_STATE.md \
    ./WORKSPACE_STATE.md 2>/dev/null || echo "  ⚠️  WORKSPACE_STATE.md non trovato, skip."

rsync -auvz -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:${TARGET_DIR}/ECO.md \
    ./ECO.md 2>/dev/null || echo "  ⚠️  ECO.md non trovato, skip."

rsync -auvz -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:${TARGET_DIR}/files_topic.md \
    ./files_topic.md 2>/dev/null || echo "  ⚠️  files_topic.md non trovato, skip."

rsync -auvz -e "${RSYNC_SSH}" \
    ${TARGET_HOST}:${TARGET_DIR}/.env \
    ./.env 2>/dev/null || echo "  ⚠️  .env non trovato sul robot, skip."

# --- STEP 2: FORWARD-SYNC (PC -> ROBOT) - Con flag --update (-u) per preservare modifiche robot ---
echo ""
echo "📤 [2/4] Forward-Sync: Aggiornamento workspace sul Robot (rispetta file più recenti sul robot)..."

# Sync del .env se necessario
rsync -auvz -e "${RSYNC_SSH}" \
    ./.env ${TARGET_HOST}:${TARGET_DIR}/.env
echo "   ✅ .env sincronizzato."

# Forward sync con -u (--update): non sovrascrive MAI file aventi data più recente sul robot
rsync -auvz --progress -e "${RSYNC_SSH}" \
    --exclude='.git/' \
    --exclude='.agent/' \
    --exclude='.cache/' \
    --exclude='build/' \
    --exclude='install/' \
    --exclude='log/' \
    --exclude='__pycache__/' \
    --exclude='*.pyc' \
    --exclude='*.log' \
    --exclude='*.tar.gz' \
    --exclude='marcus_sync*.gz' \
    --exclude='*.har' \
    --exclude='*.hef' \
    --exclude='hardware/' \
    ./ ${TARGET_HOST}:${TARGET_DIR}/

# --- STEP 3: HOT-SWAP install/ (aggiornamento Python a caldo senza ricompilare) ---
echo ""
echo "🔄 [3/4] Hot-Swap: Aggiornamento codice Python in install/ (senza rebuild)..."

# Recupera la versione Python del robot in modo sicuro (riusa il tunnel già aperto)
PYTHON_VER=$(${SSH_CMD} ${TARGET_HOST} "python3 -c 'import sys; print(f\"{sys.version_info.major}.{sys.version_info.minor}\")'")
SITE_PKGS="install/robopy_controller/lib/python${PYTHON_VER}/site-packages"

echo "   -> Target: ${TARGET_DIR}/${SITE_PKGS}/robopy_controller/"

rsync -avz -e "${RSYNC_SSH}" \
    --include='nodes/' \
    --include='nodes/**' \
    --include='robot_ai/' \
    --include='robot_ai/**' \
    --exclude='__pycache__/' \
    --exclude='*.pyc' \
    --exclude='*' \
    robopy_controller/ ${TARGET_HOST}:${TARGET_DIR}/${SITE_PKGS}/robopy_controller/

rsync -avz -e "${RSYNC_SSH}" \
    --exclude='__pycache__/' --exclude='*.pyc' \
    robopy_controller/nodes/ ${TARGET_HOST}:${TARGET_DIR}/install/robopy_controller/lib/robopy_controller/

rsync -avz -e "${RSYNC_SSH}" \
    --exclude='__pycache__/' --exclude='*.pyc' \
    launch/ ${TARGET_HOST}:${TARGET_DIR}/install/robopy_controller/share/robopy_controller/launch/

rsync -avz -e "${RSYNC_SSH}" \
    --exclude='__pycache__/' --exclude='*.pyc' \
    robopy_controller/config/ ${TARGET_HOST}:${TARGET_DIR}/install/robopy_controller/share/robopy_controller/config/

# Sincronizzazione deterministica di scripts/ (sovrascrive wrapper obsoleti per hot-swap)
rsync -avz -e "${RSYNC_SSH}" \
    --exclude='__pycache__/' --exclude='*.pyc' \
    scripts/ ${TARGET_HOST}:${TARGET_DIR}/scripts/

# --- STEP 4: PERMESSI REMOTI (eseguiti in una sola chiamata SSH) ---
echo ""
echo "🔑 [4/4] Impostazione permessi remoti..."
${SSH_CMD} ${TARGET_HOST} "
    chmod +x ${TARGET_DIR}/scripts/* ${TARGET_DIR}/*.sh ${TARGET_DIR}/robopy_controller/nodes/*.py 2>/dev/null || true
    # Sincronizza restart_hailo.sh anche nella home dell'utente
    cp -f ${TARGET_DIR}/restart_hailo.sh /home/robopy/restart_hailo.sh 2>/dev/null || true
    chmod +x /home/robopy/restart_hailo.sh 2>/dev/null || true

    # Prevenzione FM-SYS-010: Assicura symlink canonici su install/site-packages
    PKG_DEST=\"${TARGET_DIR}/${SITE_PKGS}/robopy_controller\"
    if [ ! -L \"\${PKG_DEST}/robot_ai\" ]; then
        rm -rf \"\${PKG_DEST}/robot_ai\"
        ln -sfn \"${TARGET_DIR}/robopy_controller/robot_ai\" \"\${PKG_DEST}/robot_ai\"
    fi
    if [ ! -L \"\${PKG_DEST}/nodes\" ]; then
        rm -rf \"\${PKG_DEST}/nodes\"
        ln -sfn \"${TARGET_DIR}/robopy_controller/nodes\" \"\${PKG_DEST}/nodes\"
    fi
    # Assicura symlink canonici anche in install/robopy_controller/lib/robopy_controller/
    LIB_DEST=\"${TARGET_DIR}/install/robopy_controller/lib/robopy_controller\"
    if [ -d \"\${LIB_DEST}\" ]; then
        ln -sfn \"${TARGET_DIR}/robopy_controller/nodes/attention_supervisor_node.py\" \"\${LIB_DEST}/attention_supervisor_node.py\"
        ln -sfn \"${TARGET_DIR}/robopy_controller/nodes/attention_supervisor_node.py\" \"\${LIB_DEST}/attention_supervisor_node\"
        ln -sfn \"${TARGET_DIR}/robopy_controller/nodes/respeaker_vui_node.py\" \"\${LIB_DEST}/respeaker_vui_node.py\"
        ln -sfn \"${TARGET_DIR}/scripts/respeaker_vui_node\" \"\${LIB_DEST}/respeaker_vui_node\"
        ln -sfn \"${TARGET_DIR}/robopy_controller/nodes/speaker_id_node.py\" \"\${LIB_DEST}/speaker_id_node.py\"
        ln -sfn \"${TARGET_DIR}/robopy_controller/nodes/IMU_node.py\" \"\${LIB_DEST}/IMU_node.py\"
    fi

    # Fix line endings su tutti gli script shell e wrapper in scripts/ (per sicurezza)
    find ${TARGET_DIR} -name '*.sh' -exec sed -i 's/\r$//' {} \; 2>/dev/null || true
    find ${TARGET_DIR}/scripts -type f -exec sed -i 's/\r$//' {} \; 2>/dev/null || true
    sed -i 's/\r$//' /home/robopy/restart_hailo.sh 2>/dev/null || true
    echo '✅ Permessi e symlink Hot-Swap impostati con successo.'
"

# --- Fine: chiudi il master SSH esplicitamente ---
echo ""
echo "🔒 Chiusura connessione SSH master..."
${SSH_CMD} -O exit ${TARGET_HOST} 2>/dev/null || true

echo ""
echo "=============================================="
echo " ✅ SYNC COMPLETATO CON SUCCESSO!"
echo "   PC -> Robot: codice aggiornato"
echo "   Robot -> PC: skills/logs/workspace recuperati"
echo "=============================================="
echo ""
echo "💡 Prossimo step: ssh robopy@marcus e lancia il robot con restart.sh"
