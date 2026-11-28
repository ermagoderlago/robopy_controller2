# 🤖 Marcus - Robot Capabilities & Architecture Guide

Questo documento descrive in dettaglio le capacità cognitive, motorie e visive di **Marcus**, l'architettura software residente su Raspberry Pi 5 con accelerazione Hailo-10 NPU, l'integrazione con i Large Language Models (LLM) in cloud e la roadmap per gli sviluppi futuri.

---

## 🎯 Visione & Obiettivi (Cosa fa Marcus)

Marcus è progettato per essere un **assistente domestico multimodale ed empatico**. Non è un semplice robot giocattolo, ma un agente intelligente in grado di:
1. **Comprendere l'ambiente domestico:** Mappare stanze, mobili e oggetti in 3D per muoversi e localizzarsi in sicurezza.
2. **Riconoscere gli abitanti della casa:** Identificare volti (Face Recognition) e voci (Speaker Verification) per adattare la propria personalità, preferenze e segreti a ciascun membro della famiglia.
3. **Controllare la Smart Home:** Interagire nativamente con Home Assistant per accendere luci, controllare la temperatura, avviare elettrodomestici o riprodurre musica.
4. **Fornire assistenza proattiva:** Ricordare impegni, leggere e filtrare email importanti, calcolare riassunti delle interazioni quotidiane e fare "sogni cognitivi" notturni per riordinare la propria memoria a lungo termine.

---

## ⚙️ Architettura di Sistema

```mermaid
graph TB
    subgraph "Sensori & Attuatori"
        LIDAR["Slamtec RPLIDAR C1 (360° ToF)"]
        CAM["OAK-D Lite Camera"]
        MIC["ReSpeaker USB Mic Array"]
        MOT["Waveshare Motor Driver"]
        US["Sensore Ultrasuoni"]
    end

    subgraph "Raspberry Pi 5 Host (4GB RAM)"
        NAV["Nav2 Stack & SLAM"]
        VUI["respeaker_vui_node (VAD & DSP)"]
        ABM["AudioBufferManager (16kHz PCM & AES)"]
        LIVE["live_connection_bridge_node (Gemini Live)"]
        SAS["skill_action_server (Preemptable Actions)"]
        ORCH["AI Orchestrator (robot_ai_node)"]
        SENTINEL["Lifecycle Coordinator & Memory Sentinel"]
        DAEMON["Supervisors Daemon (Battery, Standby, Governor, Watchdog)"]
        RAG["ChromaNative Store (Memory)"]
        GRAPH["Cognitive Graph (Dopamine State)"]
        SKILL["Skill Registry (HA, Nav, Alarm, Email, Search)"]
    end

    subgraph "Hailo-10 NPU (40 TOPS PCIe)"
        YOLO["YOLOv8 Object Detection"]
        SP["SuperPoint (VO Features)"]
        KWS["Streaming KWS 50 FPS (Wake Word 'Marcus')"]
        SCRFD["SCRFD Face Detection"]
        ARCF["ArcFace Face Recognition"]
        ECAPA["ECAPA-TDNN (Speaker Verification)"]
        QWEN["Qwen2 LLM (Edge on Hailo-10H NPU)"]
    end

    subgraph "Cloud Services"
        GEMINI["Gemini Live API (WebSocket)"]
        DEEP["DeepSeek (Nightly Analyst)"]
    end

    CAM --> SP
    CAM --> YOLO
    CAM --> SCRFD
    SCRFD --> ARCF
    MIC --> VUI
    VUI --> ECAPA
    ECAPA --> ORCH
    ARCF --> ORCH
    YOLO --> ORCH
    SP --> NAV
    ORCH --> RAG
    ORCH --> GRAPH
    ORCH --> SKILL
    SKILL --> MOT
    ORCH <-->|Live Voice / Intent Arbiter| GEMINI
    ORCH <-->|Edge Failover & Local Reasoning| QWEN
    ORCH --> DEEP
    US --> NAV
    LIDAR --> NAV
```

---

## 🏃‍♂️ Attuazione & Navigazione (Come si muove)

Marcus si muove su una base mobile differenziale, gestendo il movimento e la mappatura in modo robusto tramite ROS 2:

* **Controllo Motori, PCNT Hardware & Odometria Reale Fusa:** Il nodo `waveshare_motor_driver` comunica via seriale persistente (`/dev/motor_driver` a 115200 baud) con la board motori ESP32. I comandi di velocità sono filtrati da un **Profiler S-Curve Jerk Limiter di 2° ordine ($C^1$)** ($j_{max}=25.0\text{ duty/s}^2, a_{max}=5.0\text{ duty/s}$) che elimina il beccheggio e le oscillazioni elastiche dell'albero sensori (LiDAR C1 e OAK-D Lite). I canali encoder sfruttano l'unità hardware ad impulsi (PCNT) con filtro glitch da $2.0\,\mu\text{s}$ e gating hardware di direzione, calcolando gli spostamenti metrici reali a punto medio Runge-Kutta fusi con il giroscopio Z montato sullo chassis ESP32.
* **Trim Bilanciati & Anello Chiuso Anti-Stall PI a 20 Hz su Host Pi 5:** Per azzerare la deviazione verso sinistra e superare l'attrito statico (*stiction*) dei riduttori epicicloidali ad alto rapporto (~143:1 JGB37-520B), il driver implementa:
  * *Trims Simmetrici Calibrati & Stabilizzatore di Rotta REP-103:* Trim di avanzamento simmetrici 1:1 (`1.0` avanti con duty floor uniforme a `0.13`; `0.85` sx e `1.05` dx in retromarcia) e polarità giroscopica OAK-D allineata a ROS REP-103 (+Z antiorario), eliminando loop di retroazione positiva e garantendo una traiettoria rettilinea stabile e odometria /odom coerente con Nav2.
  * *Controllo Anti-Stallo a 20 Hz (`host_control_loop_20hz`):* Anello chiuso PI su Raspberry Pi 5 che monitora la velocità effettiva da encoder rispetto alla velocità comandata ($v_{actual} < 0.5 \cdot v_{cmd}$). In caso di attrito o piccoli ostacoli, inietta un surplus di duty proporzionale/integrativo limitato a $\Delta duty \le 0.30$ per vincere la resistenza meccanica, decadendo gradualmente quando le ruote prendono aderenza ($v_{actual} \ge 0.8 \cdot v_{cmd}$). Se lo stallo meccanico persiste oltre $1.0\text{s}$, il trip di sicurezza FM-MOT-002 interviene azzerando il comando per salvaguardare ponti ad H e motoriduttori.
* **Architettura di Movimento Relativo (`MotionManager` & Controllo Closed-Loop PID):** Il pacchetto `robot_ai.motion` (`MotionPrimitive`, `MotionSequence`, `MotionManager`) fornisce l'ossatura cinematico-temporale e l'anello di controllo PID closed-loop agganciato all'odometria reale degli encoder (`/odom`) per l'esecuzione di comandi di movimento diretto a distanza e angolo (es. *"muoviti in avanti di 30cm"*, *"gira a sinistra di 90 gradi"*, *"spostati indietro di 0.5 metri"*). Se il robot incontra resistenza nei piccoli movimenti, l'anello PID incrementa dinamicamente la velocità e la coppia erogata finché l'odometria non misura l'esatto raggiungimento del target.
* **Sicurezza Attiva & Diagnostica Chassis:** Il driver motori monitora costantemente lo stato del movimento per prevenire collisioni e sovraccarichi:
  * *Stallo meccanico:* se viene impartito un comando di moto ma le ruote non girano (velocità da encoder $\approx 0$ per $> 1.0$ s).
  * *Slittamento/Ostacolo:* se le ruote girano ma il robot è fermo visivamente rispetto allo SLAM (velocità visiva $v_{vo} < 0.008$ m/s per $> 1.0$ s).
  * *Sovraccarico elettrico:* se si registra una caduta di tensione della batteria $> 2.0$ V rispetto allo stato di riposo (corrispondente a un picco anomalo di assorbimento).
  Al rilevamento di una di queste condizioni, viene pubblicato uno stato `ERROR` sul topic `/diagnostics` (nodo `motor_stall`). L'orchestratore AI intercetta il diagnostico, attiva l'arresto di emergenza (`emergency_stop()`), cancella istantaneamente il goal di navigazione Nav2 (`nav_client.cancel_navigation()`), avverte l'utente vocalmente con TTS e attiva l'**Amygdala Hijack** con memorizzazione protetta indelebile dell'evento traumatico (`MemoryType.SYSTEM_EVENT`, `lambda_decay=0.0`). Al ripristino nominale, l'Amigdala riarma automaticamente lo stato a `CALM`.
* **LiDAR Planare a 360° Slamtec RPLIDAR C1 (`sllidar_node`):** Sensore Time-of-Flight (ToF) a 360° operante su `/dev/rplidar` a 460800 baud (10 Hz, 5 kHz sample rate, raggio 16 metri). Fornisce la copertura metrica 2D continua a 360° per le costmap di Nav2 (annullando ogni punto cieco in retromarcia e rotazione) e lo scan-matching geometrico ICP ad alta frequenza per lo SLAM.
* **SLAM e Localizzazione Ibrida Multi-Sensore:** Marcus supporta un'architettura duale flessibile e priva di conflitti TF REP-105:
  * *Modalità Mappatura / SLAM 3D (`--slam`):* Esegue **RTAB-Map** (`rtabmap_slam`) per generare mappe d'ambiente 2D/3D su `/mnt/ssd/rtabmap.db` con fusione duale (`Grid/Sensor: 2` Both, `Reg/Strategy: 2` Visual + ICP) e loop closure DBoW3 (`Kp/DetectorStrategy: 8`, `Rtabmap/LoopThr: 0.20`). Consente l'esportazione immediata della mappa 2D tramite lo script dedicato `./scripts/save_map.sh [nome_mappa]` (salvata in `/mnt/ssd/maps/[nome].yaml` e `.pgm`).
  * *Modalità Navigazione Mappa Statica (`--amcl --map=...` - Opzione A, FM-NAV-030):* In ambienti già mappati, attiva **Nav2 AMCL** (Adaptive Monte Carlo Localization) accoppiato al `nav2_map_server` a 10 Hz su `/scan`. Questa modalità azzera le derive angolari (wheel scrub) e i fallimenti ICP durante curve strette o rotazioni rapide. In questa configurazione RTAB-Map disattiva l'aggiornamento memoria e il broadcast TF (`publish_tf: false`), mantenendo attive la proiezione 2.5D e le memorie visive TRINITY senza generare conflitti sull'albero TF.
* **Odometria Visivo-Inerziale & Robustezza (`fast_flow_vo_cpp` & `localization_fuser_node`):** Fusione locale ad alta frequenza (30-50 Hz) che unisce la dinamica lineare degli encoder ruote (con polarità normalizzata a doppio encoder decrementale) con l'heading immediato del giroscopio BMI270 a 200 Hz (orientamento conforme a REP-103 con inversione asse Y telecamera DepthAI: $\omega_{z,ros} = -\omega_{y,cam}$) e compensazione dinamica del pitch sag a $8^\circ$. Garantisce deriva nulla da fermo e coerenza bidirezionale con lo scan-matching 360° del LiDAR RPLIDAR C1 su RTAB-Map, eliminando qualsiasi distorsione della mappa. Non usa `robot_localization` EKF per prevenire blocchi o deadlock storici da flag IMU non conformi (`FM-NAV-004`).
* **Supervisor di Sicurezza & Interlock Hardware ESP32:** Il nodo `robot_health_supervisor.py` valuta continuativamente le soglie di confidenza VIO, temperatura CPU, occupazione RAM e tensione batteria nei tre stati GREEN, YELLOW e RED. In caso di anomalie critiche (RED) o perdita del sensore di visione ($>300\,\text{ms}$), emette una frenata attiva a Priorità 0 su `/cmd_vel_mux/input/safety_override`. A livello hardware, l'ESP32 gestisce in autonomia 3 sensori ad ultrasuoni e paraurti meccanici cablati direttamente ai bridge H per il freno di emergenza fisico in caso di distacco della telecamera.
* **Evitamento Ostacoli, Autocalibrazione & Auto-Consapevolezza (No STVL):**
  > [!IMPORTANT]
  > Per preservare la CPU e la RAM sul Raspberry Pi 5, **è vietato l'uso di STVL 3D**. Marcus proietta i dati visivi 3D in una **griglia 2.5D locale** con decadimento temporale tramite il nodo custom `semantic_costmap_injector.py`.
  * **Continuous Extrinsic Auto-Calibration & Self-Healing Camera Sag (`extrinsic_camera_calibrator.py`):** Sistema di auto-consapevolezza che rileva l'inclinazione (pitch sag) della OAK-D Lite dovuta alle vibrazioni meccaniche tramite regressione RANSAC del piano terra. Invia allarmi di diagnostica su `/diagnostics` e `/robot/health_status` (Consapevolezza), ed aggiorna a caldo il TF di inclinazione fotocamera e pulisce la costmap dai ghost obstacles (Sistemazione Proattiva).
  * **Rilevamento Ostacoli Negativi (Prevenzione Caduta Scale):** Algoritmo *Depth-Gradient Hole Raycasting* integrato in `semantic_costmap_injector.py` che scansiona la profondità della telecamera 3D per dislivelli ($\Delta Z > 15\text{ cm}$) ed inietta ostacoli letali in costmap prima che il robot possa cadere.
  * **Safe Recovery & Persistence Policy Nav2 (FM-NAV-042):** In caso di stallo in passaggi angusti o contro gambe di tavoli/sedie, le costmap Nav2 operano con `combination_method: 1` (Maximum) e la sequenza di recupero (`nav2_survival_bt.xml`) esegue un disimpegno lineare di 22 cm con rotazione controllata di sicurezza a 45° (`DisengageSpin`) per deviare la prua dall'ostacolo e ripianificare senza incorrere in abort a catena. Inoltre, `frontier_explorer_node.py` integra lo stuck recovery automatico con reset della blacklist e soglia frontiere a 0.25m per navigare agilmente attorno all'arredamento domestico.
* **Nav2 Stack Avanzato, Collision Monitor & Sblocco Rotazioni MPPI:**
  * *Collision Monitor Tarato a Due Zone:* Il nodo `nav2_collision_monitor` intercetta i comandi di velocità da `controller_server` (`cmd_vel_nav`) e pubblica sul topic motori `/cmd_vel`:
    - **Poligono Stop ($[-0.14, 0.20] \times [-0.14, 0.14]\text{ m}$):** Arresto istantaneo se un ostacolo entra nel footprint fisico reale del robot, con filtro `min_range: 0.06m` per evitare auto-riflessioni laser sui supporti hardware dello chassis.
    - **Poligono Slowdown ($[-0.18, 0.35] \times [-0.25, 0.25]\text{ m}$):** Rallentamento progressivo al $70\%$ della velocità ($v \approx 0.182\text{ m/s}$), rigorosamente superiore alla soglia di attrito statico / stiction motori ($\approx 0.10\text{ m/s}$).
    - **Sorgenti di Rilevamento:** Fusione duale LiDAR planare ToF `/scan` a 360° e nuvola punti ostacoli 3D/dislivelli `/hailo_semantic_obstacles_pc` con timeout a 5.0s per prevenire blocchi da dropout pointcloud.
  * *Sblocco Rotazioni Sul Posto MPPI (`base_min_turning_radius: 0.0`):* L'azzeramento del raggio minimo di sterzata sblocca la cinematica differenziale pura per Nav2, consentendo a Marcus di ruotare sul posto per orientarsi verso i centroidi delle frontiere libere senza incorrere in stalli o traiettorie impossibili.
  * *Incremento Velocità di Crociera (+30%):* La velocità massima lineare del controller MPPI è impostata a $0.26\text{ m/s}$ negli spazi aperti, consentendo spostamenti rapidi e fluidi nel rispetto del vincolo di sicurezza (Zona Rossa: $v_{max} \le 0.40\text{ m/s}$).

* **Esplorazione Autonoma a Frontiere (`frontier_explorer_node.py` / `explore_lite`) & Epurazione Radicale NoMaD:**
  * *Motore Multi-Criterio con Bias Semantico:* Mappatura autonoma dell'ambiente basata sulla frontiera tra celle note libere e celle sconosciute. La funzione di utilità combina dimensione della frontiera, distanza dal robot e bonus semantico verso aree prioritarie (porte aperte, corridoi, oggetti target).
  * *Meccanismi Anti-Loop e Watchdog:* Watchdog temporale a 45 secondi, blacklist circolare ($R=0.20\text{ m}$) delle frontiere irraggiungibili per evitare cicli infiniti e isteresi decisionale per prevenire oscillazioni tra frontiere equicariche.
  * *Dual Mode (EXPLORE vs HUNT):*
    - **Modalità EXPLORE:** Mappatura autonoma sistematica dell'intero appartamento.
    - **Modalità HUNT:** Caccia attiva a target semantici (*"Marco"*, *"chiavi"*, *"sedia"*, *"persona"*). L'esplorazione a frontiere guida il robot verso aree ignote con bias; non appena il target viene rilevato dalla NPU Hailo (YOLOv8s-seg o VLM con confidenza $\ge 0.60$), il goal di frontiera viene pre-emptato, il robot calcola una posa di standoff a $0.85\text{ m}$ e si avvicina direttamente al bersaglio, notificando l'evento su `/exploration/target_event`.
  * *Epurazione Radicale NoMaD:* Il modello fondazionale NoMaD e tutti i pacchetti/script/test correlati sono stati fisicamente eliminati dal workspace. L'intera esplorazione e ricerca bersagli è ora gestita in modo affidabile, deterministico e leggero dal nodo a frontiere.

* **Controllo Cognitivo TRINITY della Navigazione & Conversational Barge-In:**
  * *Piena Autorità LLM (Divieto Tassativo Keyword Scripting):* Tutte le azioni attive del robot (avvio navigazione verso stanze, inizio esplorazione frontiere, caccia al target semantico, allineamenti rotazionali) DEVONO essere decise e deliberate unicamente dalla LLM (Gemini Live / TRINITY tramite Function Calling strutturato) e MAI scatenate da script deterministici con ricezione cieca di parole chiave (euristiche pericolose che generano falsi positivi e moti involontari distruttivi).
  * *Unica Eccezione Tassativa - Fast-Path Arresto Immediato (<10ms):* I soli comandi vocali di arresto d'emergenza ("fermati", "stop", "alt", "basta", "blocca") mantengono il fast-path locale immediato (<10ms) per azzerare istantaneamente `/cmd_vel` e fermare fisicamente il robot prima di qualsiasi pericolo o collisione, bypassando la latenza cloud.
  * *Preflight Scan-to-Map con Check Carica e Spazio Libero (FM-NAV-035):* Prima di avviare l'esplorazione su mappa statica, verificare la covarianza e lo scan-to-map matching ($\ge 65\%$, covarianza $< 0.08$). Se disallineato, eseguire lo spin a 360° ESCLUSIVAMENTE se il robot NON è in carica (per salvaguardare la docking station) e solo in presenza di spazio libero circostante ($\ge 0.28\text{m}$).
  * *Conversational Barge-In Safe:* Se l'utente parla a Marcus mentre è in movimento esplorativo, il robot arresta immediatamente la marcia (`pause_for_dialogue()`, `/cmd_vel = 0`) per prestare totale attenzione e concentrarsi sul dialogo. Al termine del parlato, se non è stato dato l'ordine di fermarsi, riprende fluidamente la missione (`resume_after_dialogue()`).
  * *Consapevolezza CAG & Memoria MAG:* Il metaprompt include in tempo reale lo stato di missione (`[ENV] Exploration: ACTIVE/HUNT`). Ogni missione esplorativa e ogni bersaglio scoperto vengono salvati in SQLite WAL come fatti semantici (`NAVIGATION_EVENT`), permettendo a Marcus di spiegare cosa sta facendo, dove sta andando e cosa ha incontrato.
* **Gestione Alimentazione, Battery Management System (BMS) & Voltage Feed-Forward:**
  Marcus dispone di un'architettura di alimentazione a doppio binario (*Power Path OR-ing* tramite diodi ideali). La tensione e la corrente del bus `DC_IN` (proveniente direttamente dalla batteria LiPo 3S2P senza step-down) vengono campionate con precisione dal sensore digitale **Texas Instruments INA219 (I2C 0x42, shunt 10 mOhm)** a bordo della scheda ESP32 Waveshare. Il nodo `battery_manager_node.py` gestisce:
  * *Rilevamento Carica/Rete:* Tensione di bus a **12.80V** ($V \ge 12.70\text{V}$) con isolamento della chimica batteria, inibizione di docking e allarmi, e pubblicazione di stato `"IN CARICA (12.8V)"` su Foxglove Studio.
  * *Filtro Anti-Sag & Persistenza (3s):* Media mobile circolare a 20 campioni (5Hz) con timer di persistenza a 3.0s per innescare solo allarmi reali di rientro cuccia (`/robot/docking/trigger` a 9.90V) ed arresto critico (`/robot/system/shutdown` a 9.00V).
  * *Compensazione Feed-Forward di Tensione:* Scaling continuo dei comandi di velocità ruote $PWM_{comp} = PWM \times (11.10\text{V} / V_{eff})$ per mantenere costante e lineare la dinamica motoria anche a batteria scarica, con limitatore dinamico al 50% in modalità ECO ($V \le 10.20\text{V}$).
  * *Demone OS Graceful Shutdown:* Protezione hardware attiva da battery cliff per salvare e sincronizzare in sicurezza i filesystem NVMe/SD prima dello stacco BMS.

* **Smart Standby & Sensor Power-Save Manager (`sensor_standby_manager.py` - FM-PWR-001):**
  Per evitare l'usura meccanica a vuoto del rotore ToF del LiDAR RPLIDAR C1 e l'accumulo ridondante di nodi nel database SLAM, Marcus entra in standby automatico se sosta immobile per oltre **2 minuti (120s)** senza perturbazioni inerziali (norma accelerazione limitata alla sola gravità $g \approx 9.81\text{ m/s}^2 \pm 0.35\text{ m/s}^2$):
  * Arresta il motore del LiDAR (`/stop_motor`) e congela RTAB-Map (`/rtabmap/pause`).
  * Si risveglia istantaneamente al rilevamento di una perturbazione esterna via IMU (urto, spinta, sollevamento) o ricezione di `/cmd_vel`.
  * *Hardware Motion Gating:* Trattiene il moto delle ruote (`/robot/motion_gate == False`) durante lo spin-up del rotore LiDAR (~1.0s), consentendo il movimento solo quando la mappa e le scansioni a 360° sono pienamente operative.
* **Allocazione Vincolante Database SLAM su SSD NVMe (FM-NAV-020):**
  Il database RTAB-Map risiede tassativamente ed esclusivamente su `/mnt/ssd/rtabmap.db`. È severamente vietata qualsiasi scrittura di mappe sulla MicroSD interna per prevenire la saturazione del disco (`[Errno 28] No space left on device`) e runaway log.
* **Visualizzazione 3D & Modello URDF (`robot_description` & `robot_state_publisher`):**
  Il nodo ROS 2 standard `robot_state_publisher` è configurato per caricare l'URDF completo del robot (`urdf/robopy.urdf`) e pubblicare il topic `/robot_description` a 5.0 Hz unitamente all'albero delle trasformate cinematiche su `/tf_static`. In Foxglove Studio o RViz, il modello 3D del robot (corpo chassis, cingoli/ruote differenziali, torretta ToF RPLIDAR C1 a Z=0.18m, gruppo OAK-D Lite a Z=0.2616m e mesh STL `Marcus.stl`) compare posizionato e orientato correttamente in tempo reale sulla mappa e rispetto a `/odom`.
* **Sicurezza Attiva:** Il modulo `reactive_safety.py` gestisce l'arresto d'emergenza in caso di rilevamento ostacolo immediato tramite il sensore a ultrasuoni (`ultrasonic_sensor`) o disconnessioni della telecamera.
* **Percezione Autonoma, Mappatura a Frontiera & Navigazione Ibrida Gerarchica (Book-to-Skill V2 / Milestones 1-6):**
  Marcus integra un'architettura completa per l'autonomia spaziale e semantica in ambienti interni complessi:
  * *Registro Semantico delle Stanze (`mag_room_registry.py` & `rooms_metadata.yaml`):* Mappa metrica 2D continua (YAML + PGM) per piano, arricchita con partizioni poligonali delle stanze, centroidi geometrici, cluster di embedding VPR CosPlace 512D e firme geometriche LiDAR 360° memorizzati in SQLite WAL (`mag_database.py`).
  * *Mappatura Autonoma a Frontiera & HRI Safety Gate (`mapping_state_machine.py` & `frontier_explorer_node.py`):*
    - Gate di sicurezza luminanza: inibisce la mappatura visiva se il livello medio dell'immagine è $< 25/255$ lux, autorizzandola se $> 30/255$ lux.
    - Macchina a stati HRI con protocollo vocale prima del movimento: richiesta esplicita di autorizzazione, sollecito dopo 120s di silenzio e aborto sicuro con standby a 300s se non confermato.
    - Clustering delle frontiere libere/inesplorate con navigazione progressiva fino a frontiere residue $< 0.40\text{ m}$.
    - Ottimizzazione globale del grafo SLAM (bundle adjustment RTAB-Map) con incremento RAM $< 80\text{ MB}$, ed esportazione atomica su SSD NVMe (`/mnt/ssd/maps/<ambiente>.yaml` e `.pgm`).
  * *Riconoscimento Ambienti Multimodale & Localizzazione al Buio (`vpr_room_recognizer.py`, `lidar_room_recognizer.py`):*
    - Diurno/Illuminato: Estrazione embedding CosPlace 512D su Hailo-10H NPU in $< 50\text{ ms}$, con riconoscimento stanza ad alta confidenza (similarità coseno $> 0.84$).
    - Buio Totale (0 lux): Disattivazione della visione e riconoscimento geometrico dell'ambiente tramite rotazione controllata a 360° con LiDAR ToF RPLIDAR C1, convergenza AMCL con traccia covarianza $< 0.08$ entro $\le 2$ rotazioni e risoluzione automatica del kidnapped robot all'avvio.
  * *Interfaccia Vocale & Situational Awareness (`vui_dialogue_engine.py` & `destructive_confirmation_gate.py`):*
    - Risposte fluide in linguaggio naturale alle query: *"Dove ti trovi?"*, *"In quale mappa stai navigando?"*, *"Cosa vedi?"*.
    - Normalizzazione Unicode per apostrofi tipografici (`’`, `‘`) e backtick (`` ` ``).
    - Gate di conferma a 30 secondi con gestione robusta delle elisioni preposizionali italiane (*"aggiorna la mappa dell'ufficio"* $\to$ stanza `"ufficio"`).
    - Risoluzione conflitti vocali: priorità assoluta alla negazione (*"non confermo"* blocca ogni azione).
  * *Navigazione Ibrida Gerarchica & Ricerca Target (`hybrid_target_seeker.py`):*
    - **Fase 1 (Nav2 Macro):** Macro-navigazione verso il centroide della stanza target tramite action client Nav2 e MPPI controller.
    - **Handover FSM:** All'arrivo nel locale, Nav2 disingaggia il controllo macro e attiva la perlustrazione a frontiere locali (`frontier_explorer_node` in modalità `HUNT`).
    - **Fase 2 (Frontier Local Search):** Perlustrazione visiva dei punti ciechi confinata geometricamente all'interno del poligono della stanza target (containment a 3 zone: Free, Soft Buffer, Hard Turnaround con timeout a 120s).
    - **Fase 3 (Visual Servoing & Sighting):** Gating rilevamento Hailo YOLO con confidenza $\ge 0.55$; aggancio target, disattivazione istantanea perlustrazione e avvicinamento in visual servoing proporzionale conforme ai limiti di sicurezza SPEC-01 ($|v| \le 0.30\text{ m/s}, |\omega| \le 1.0\text{ rad/s}$), arresto di precisione a distanza $\le 0.30\text{ m}$, riproduzione chime sonoro e annuncio vocale di completamento.


---

## 💬 Interfaccia Vocale & Conversazione (VUI)

La Voice User Interface (VUI) è il canale primario di interazione di Marcus:

* **100% NPU Continuous Listening & Wakeword (Hailo-10H KWS):** Il motore commerciale Picovoice Porcupine è stato completamente rimosso dal workspace. L'ascolto sempre attivo della parola chiave "Marcus" è gestito localmente in hardware tramite modello Keyword Spotting (KWS) su NPU Hailo-10H.
* **DSP & VAD (Voice Activity Detection):** Il nodo `respeaker_vui_node.py` elabora l'audio dall'array microfonico USB ReSpeaker a 16kHz PCM a 16-bit. Include profilazione automatica del silenzio (noise floor subtraction), guadagno adattivo AGC (1.0x-4.0x con base 2.5x), filtro Passa-Alto Butterworth @ 140 Hz (HPF) per abbattere il ronzio della ventola del Pi 5, pre-roll ridotto a 500ms (latenza minima) e gate dinamico per la sensibilità far-field (1-3 metri).
* **Interfaccia Seriale & LED ReSpeaker Lite (`respeaker_interface_node.py` - FM-VUI-024):** Comunica via porta persistente deterministica `/dev/respeaker` (con fallback automatico su `/dev/serial/by-id/*` e `/dev/ttyACM*`) con il microcontrollore Seeed XIAO ESP32-S3 per il controllo hardware dei LED RGB di stato (`IDLE`, `LISTENING`, `THINKING`, `ERROR`) ed il watchdog heartbeat.
* **Speaker Voice Print & Enrollment (`voiceprint_manager.py`):** Riconoscimento delle persone dal timbro vocale tramite l'estrazione di Speaker Embeddings su NPU (soglia di similarità coseno `>= 0.72`). Supporta l'Enrollment vocale via frase *"registra la mia voce come Luca"*.
* **Ambient Memory & Memory Decay Engine (`memory_decay_engine.py`):** Durante l'ascolto passivo, Marcus traccia le conversazioni dell'ambiente circostante. L'algoritmo di oblio (Memory Decay) elimina i rumori o le frasi futili preservando solo le informazioni salienti. Gli ultimi 3 minuti di ascolto passivo beneficiano di immunità temporale assoluta dal decay.
* **Context Handoff a Gemini Live API, Keepalive & Gating Deterministico (FM-VUI-035b, FM-VUI-036, FM-VUI-038, FM-VUI-039):** L'interfaccia ed i colori dei LED rimangono inalterati. Al rilevamento di "Marcus", l'orchestratore avvia la sessione WebSocket bidirezionale con Gemini Live iniettando nel prompt iniziale il contesto ereditato dall'ascolto passivo recente.
  * *Gating Conversazionale ad ActivityStart & Reset VAD:* La validità temporale del turno viene valutata all'inizio del parlato (`activity_start`) e non al termine (`activity_end`), garantendo che anche frasi articolate e complesse (>8s) vengano processate integralmente senza drop. Alla rilevazione della wake word lo stato VAD viene resettato per prevenire falsi EOS immediati. Se l'utente ripete "Marcus" durante l'ascolto, la finestra viene automaticamente estesa (`_start_listen_timer()`).
  * *Resilienza DAC Stream, Jitter Buffer Adattivo & Fluidità Parlato (FM-VUI-038, FM-VUI-040):* Lo stream di output PyAudio verso il DAC hardware USB (ReSpeaker Lite) include il meccanismo di auto-riapertura preventiva `_ensure_out_stream()`. La riproduzione vocale dal cloud LLM e TTS è protetta da un Jitter Buffer adattivo a 4 chunk (~160ms) con timeout di svuotamento anti-fame a 100ms e continuità dei filtri `audioop.ratecv`, eliminando scatti, interruzioni ed underrun ALSA (XRUN) per un parlato naturale, fluido e con volume pieno (35%).
  * *Hard Ceiling Conversazionale, RMS Pre-Gate & Telemetria VUI (FM-VUI-041):* La finestra di ascolto è protetta da un tetto massimo assoluto di 15 secondi contro loop infiniti causati da rumore o auto-ascolto. Il WebRTC VAD Mode 2 (Balanced) è vincolato da un pre-gate `rms > 50.0`. Su `/robopy/vui/diagnostics` vengono pubblicate le metriche di salute VUI (stato d'ascolto, attività voce, RMS e coda di riproduzione).
  * *WebSocket Keepalive & Zombie Recovery (FM-VUI-039):* Durante l'inattività prolungata, un task periodico a 45s invia micro-ping applicativi mantenendo vivo il socket TCP/TLS verso Google Cloud contro i timeout NAT/firewall. Se il server non risponde entro 8s dopo `activity_end` (watchdog turno), la sessione zombie viene chiusa e riconnessa istantaneamente.
  * *Supervisione Watchdog Host:* `scripts/watchdog.sh` monitora attivamente `respeaker_vui_node`, garantendo il riavvio automatico (<10s) in caso di stallo ALSA/USB o crash del driver.


---

## 🧠 Accelerazione Hardware (Hailo-10 NPU)

L'HAT Hardware Raspberry Pi AI HAT+ ospita una **Hailo-10 NPU** da 40 TOPS collegata via PCIe Gen 3. Gestita nativamente tramite il driver C++ High-Performance `hailo_bridge_node_cpp` (`<hailo/infer_model.hpp>`, HailoRT 5.1 InferModel API), azzera l'overhead del GIL Python (carico CPU <15% su Core 2-3) e supporta Lazy Publishing per la trasmissione di immagini annote. Gestisce il binding dinamico di tutti gli stream di input per HEF multi-rete congiunti (`marcus_unified.hef`), la decodifica anchor-free YOLOv8 DFL a 3 scale (80x80, 40x40, 20x20) e l'NMS veloce direttamente in C++. Marcus la sfrutta per eseguire reti neurali pesanti localmente a FPS elevati:

1. **YOLOv8-seg / YOLOv8 Detection:** Rilevamento in tempo reale di 80 classi di oggetti (persone, sedie, tavoli, divani, ecc.) con etichette in italiano, preprocessing con Letterbox 1:1 isotropo (padding 114), confidenza calibrata $\ge 0.55$ e stream a colori RGB nativo per eliminare falsi positivi su arredi (FM-VIS-009). Pubblicazione sincrona su `/hailo/detections` e `/hailo/semantic_objects` per la costmap 2.5D di Nav2. Consultare la guida ufficiale di compilazione in [`docs/guides/HAILO_HEF_COMPILATION_GUIDE.md`](docs/guides/HAILO_HEF_COMPILATION_GUIDE.md).
2. **YOLOv8s-pose v5.1.0 (Pose Tracking & Skeleton Detection):** Stima della posa corporea a 17 keypoint anatomici COCO eseguita su NPU Hailo-10H (`yolov8s_pose.hef` v5.1.0, 18.2MB, 4 contesti) su `VDevice` condiviso con YOLOv8s-seg e ArcFace. Il decoder C++ multiscala (stridi 8, 16, 32) combina la testa di classificazione attiva (`cls_ptr >= 0.80–0.96`), l'IoU del box DFL (`0.90–0.99`) e l'energia articolare con un-letterbox isotropo dedicato (`pose_scale_`), garantendo che lo scheletro segua con precisione anatomica i movimenti dinamici di testa, braccia, busto e gambe (FM-VIS-010, FM-VIS-011, FM-VIS-013).
3. **SuperPoint:** Estrattore di feature visive puntiformi integrato nel driver della telecamera per l'odometria visuale C++.
4. **NetVLAD (Backbone):** Modello di localizzazione globale (VPR) che permette al robot di riconoscere istantaneamente in quale stanza si trova. Il backbone di estrazione gira su NPU e il pooling (soft-assignment) viene eseguito in host CPU tramite NumPy/C++ per aggirare i limiti del compilatore, pubblicando descrittori a 4096 dimensioni su `/hailo/vpr/descriptor`.
5. **Biometria Facciale Real-Time C++ (`arcface_mobilefacenet.hef` su Shared `VDevice`):** A partire dai keypoint facciali ad alta confidenza (`left_eye`, `right_eye`, `nose`) estratti da `yolov8s_pose`, `hailo_bridge_node_cpp` calcola l'allineamento di similitudine 2D a 3 punti (`compute_similarity_3pt`) su crop `112x112` ed esegue `arcface_mobilefacenet.hef` (2.6MB, 4.6ms su NPU) producendo embedding biometrici 512-dim L2-normalizzati ($\|v\|_2 = 1.0$). Riconosce con il **100% di accuratezza (12/12 su archivio)** le 7 persone registrate (`edoardo`, `filippo`, `isabella`, `jacopo`, `luca`, `luisella`, `rosaria`), pubblicando `/hailo/face/detections`, `/hailo/face/identity` e `/identity/active_person`.
6. **Local LLM & VLM (Qwen2 / Qwen2-VL su Hailo-10H NPU):** Modello di linguaggio e visione integrato localmente tramite la suite Hailo GenAI (`hailo_qwen_client.py`), condividendo l'hardware con l'NPU bridge per garantire operatività e dialogo conversazionale naturale anche in assenza di connessione Internet o quando le quote API cloud risultano temporaneamente esaurite.
7. **ECAPA-TDNN (Speaker Verification):** Estrazione dell'impronta vocale (embedding 192-dim) per verificare chi sta parlando.
8. **Requisiti Energetici Hardware (SPEC-06 / FM-PWR-002):** A pieno carico computazionale (NPU + OAK-D + SSD NVMe), il Raspberry Pi 5 richiede **5.10V - 5.25V @ 5A** continui (25W). L'alimentazione deve provenire da step-down sincrono tarato a 5.20V-5.25V collegato direttamente ai pin GPIO 2/4 (5V) e 6/9 (GND) con conduttori 18-20 AWG, per prevenire brownout del PMIC DA9091 causati dalla caduta resistiva dei cavi USB sottili.

---

## 🧠 Il Cervello Cognitivo: Architettura Triadica TRINITY (RAG + CAG + MAG)

Marcus combina tre paradigmi armonizzati di memoria e contesto gestiti dal motore centrale **`TrinityEngine`** (`robopy_controller.robot_ai.trinity`):

1. **RAG (Knowledge & Code Retrieval):**
   * *Knowledge Base Locale (`marcus_knowledge_base`):* Indicizzazione e chunking intelligente di documenti tecnici, datasheet hardware, librerie e codice Python locale per rispondere a domande di programmazione e architettura.
   * *Memory Store Conversazionale (`chroma_native_store.py`):* Database vettoriale ChromaDB per il richiamo semantico dei dialoghi recenti e definizioni apprese.
2. **CAG (Context-Augmented Generation - "Qui ed Ora"):**
   * *Context Awareness in Tempo Reale (`cag_aggregator.py`):* Monitoraggio deterministico con cache a 5.0s di telemetria hardware (carico CPU 4-core, RAM libera, temperatura SoC, tensione batteria, stato rete), topologia dei nodi ROS 2, ring buffer degli ultimi 5 errori/traceback e snapshot ambiente (stanze VPR, volti/voci, oggetti YOLO, stato Home Assistant).
3. **MAG (Memory-Augmented Generation - Autobiografia & Persistenza):**
   * *Memoria Episodica Atomica (`mag_database.py`):* Database relazionale SQLite con journaling WAL e indici FTS5 per la persistenza sicura da blackout di ogni interazione e riassunto episodico.
   * *Zettelkasten Semantica (`mag_zettelkasten.py`):* Riconoscimento e deduplicazione (cosine similarity > 0.85) di fatti tecnici, configurazioni hardware e preferenze utente persistenti.
   * *User Profile Engine (`mag_user_profile.py`):* Tracciamento continuo del profilo, livello tecnico, preferenze di linguaggio/stile di ciascun utente.
   * *Hybrid Search (RRF):* Ricerca ibrida multi-modale che fonde full-text search BM25 ed embedding similarity.
4. **Metaprompt Fusion Engine (`metaprompt_fusion.py`):**
   * Assemblatore deterministico che orchestra le sezioni `[RUOLO DEL ROBOT]`, `[MEMORIA STORICA (MAG)]`, `[CONTESTO ATTUALE (CAG)]`, `[CONOSCENZA RECUPERATA (RAG)]` con token budgeting rigido (~2200 token) per prevenire saturazioni del context window.
5. **Nightly Dream (`nightly_dream_service.py` & `mag_dream_consolidation.py`):**
   * Alle 03:00 del mattino, Marcus consolida le memorie della giornata, esegue potatura sinaptica Ebbinghaus e archivia insight e fatti permanenti in SQLite.
6. **Skill Registry:** Catalogo dinamico di tool fisici (HomeAssistant, Navigation, Exploration, Alarms, Email, Terminal).

---

## 📈 Stato Attuale (Cosa funziona bene ora)

* **Architettura Ibrida Cloud/Edge & Fast-Bypass (<1s):** Integrazione fluida e resiliente tra Gemini Live API in cloud e Qwen2 su NPU Hailo-10H on-device. In caso di esaurimento quota/spending cap Google Cloud (`429 RESOURCE_EXHAUSTED`), il Circuit Breaker entra istantaneamente in stato `OPEN` (cooldown 300s) e instrada direttamente le query a Qwen2 locale in **758 ms** (>84% di speedup rispetto a oltre 4.7s), senza mai lasciare Marcus muto o in stallo.
* **Mappatura Semantica e YOLO Real-Time:** Integrazione end-to-end delle rilevazioni YOLO reali dell'NPU Hailo-10H con la costmap Nav2 e il mapper C++ (Visual Fusion), dotata di stima 3D geometrica thread-safe e temporal decay dinamico degli ostacoli.
* **Riconoscimento Facciale Integrato:** Riconoscimento offline di estranei e persone della casa basato su NPU (SCRFD + ArcFace).
* **Enrollment Dinamico VUI (Volto):** Dicendo *"Marcus, ti presento Edoardo"*, il robot avvia una sessione di cattura automatica del volto, calcola la media degli embedding estratti su NPU, crea un profilo `.npy` robusto e inizia immediatamente a riconoscere Edoardo nei frame successivi.
* **Biometria Vocale (Speaker ID):** Riconoscimento dell'identità dell'utente semplicemente ascoltando la sua impronta vocale (192-dim embeddings), consentendo l'identificazione anche a robot di spalle.
* **Enrollment Dinamico VUI (Voce):** Dicendo *"Marcus, registra la mia voce come Luca"*, il robot avvia la sessione di cattura accumulando segmenti audio puliti, mediando e normalizzando i vettori di embedding vocali per poi salvarli come impronta permanente `.npy`.
* **DSP Audio Robusto & Calibrazione Far-Field VUI:** Filtro passa-alto a 140 Hz per sopprimere il rumore ventola del Pi 5, pre-roll a 500ms, sensibilità wakeword tarata a 0.75, timeout ascolto a 6.0s e guadagno 1.3x che azzerano i falsi positivi da TV o rumori domestici.
* **Bassi Consumi RAM/CPU:** LRU Cache ridotta a 64 vettori, uso di float16 reale, core pinning del bridge NPU sui core CPU 2 e 3 e limitazioni del contesto HA mantengono l'utilizzo di memoria stabilmente sotto il tetto critico dei 4GB.
* **Ottimizzazione CPU & Kernel Sys (4-Phase Optimization):** Isolamento Unicast CycloneDDS (`<AllowMulticast>spdp</AllowMulticast>`) che riduce la CPU di sistema dal 81.8% al 31.7%; demone unificato `marcus_supervisors_daemon` che raggruppa 6 nodi supervisori in un unico processo; throttling publisher-side su batteria (2 Hz) e odometria/TF a fermo (5 Hz); consolidamento di 7 nodi `static_transform_publisher` nel `robot_state_publisher` URDF nativo.
* **Affidabilità e Tempi di Risposta Certificati su ROS 2:**
  - Richieste operative e telemetria: **510 ms** (funzione diretta).
  - Risposte conversazionali locali: **758 ms** (Qwen locale su Hailo NPU).
  - Fast-Path arresto di sicurezza: **278 ms** (comandi "fermati subito").

---

## 🚀 Sviluppi Futuri (Roadmap)

### Sprint 5: Memory Decay Bio-Ispirato, Amigdala e DMN (Completato)
* **Obiettivo:** Implementare la curva dell'oblio di Ebbinghaus per la gestione della memoria ChromaDB ed il cervello cognitivo superiore.
* **Funzionalità:** 
  * Il sotto-modulo `robopy_controller/robot_ai/cognitive/` gestisce la dinamica sinaptica (`synaptic_strength`, `recall_count`, `lambda_decay`, `amygdala_protected`).
  * L'Amigdala Digitale esegue l'elaborazione rapida Low Road (RMS/ZCR per stress vocale, pericoli ambientali, anomalie hardware) ed applica l'Hijack (arresto ed interrupt) o l'Anxious Vigilance (riduzione velocità MPPI al 50% tramite Fear Conditioning).
  * Il Default Mode Network (DMN) estrae intenzioni proattive durante l'inattività del robot.
  * Il ciclo del Sogno Notturno esegue la potatura sinaptica fisica su ChromaDB liberando la memoria RAM.

### Milestone 2: Cognitive Intent & Fast-Path Safety Arbiter (Completato)
* **Obiettivo:** Arbitraggio ibrido ultra-rapido tra moto operativo locale (NPU Hailo-10H Qwen2) e dialogo cloud (Gemini Live), con arresto hardware istantaneo (<10 ms).
* **Funzionalità:**
  * **Fast-Path Emergency Stop (<10 ms):** Intercettazione deterministica di frasi di stop su Vosk partial ASR e pubblicazione immediata a priorità di `Twist(0,0)` su `/cmd_vel_mux/input/safety_override` e interrupt conversazione su `/ai/conversation/interrupt` (tempo medio ~26 µs, hardware dispatch < 2 ms).
  * **Cognitive Intent Classifier (<1.5 ms):** Classificatore pattern-scored a due tier con 100% di accuratezza su 100 prompt categorizzati del benchmark (50 operativi, 50 conversazionali). Latenza p99 di ~42.4 µs.
  * **Connectivity Arbiter (<100 ms failover):** Monitoraggio latenza di rete con filtro esponenziale smoothed EMA ($0.7 \cdot EMA + 0.3 \cdot sample$) e failover automatico verso Qwen2 locale in caso di latenza > 500 ms o caduta socket.
  * **Master Hybrid Router:** Entry-point unificato per l'instradamento intelligente e resiliente.

### Evoluzione Bio-Cognitiva: Omeostasi MAL, Gesti Visivi e Nuove Skill (Ottobre 2026)
* **Obiettivo:** Dotare Marcus di un comportamento organico, proattivo e sempre vigile ("sempre acceso") con omeostasi a due velocità e cooperazione tra NPU Hailo-10H, OAK-D Lite e LLM.
* **Funzionalità Operative:**
  * **Percezione a Due Velocità (Sistema 1 vs Sistema 2):**
    - *Sistema 1 continuo (C++ a 10 Hz):* `marcus_semantic_mapper_cpp` (Core 2,3) calcola in tempo reale l'Indice di Sorpresa Spaziale 3D $S(\mathcal{O}_i) \ge 0.38$ confrontando la scena con RTAB-Map.
    - *Sistema 2 omeostatico (`HomeostaticDriveEngine`):* Modello MAL (Mutual Activation Limit) con tre pulsioni concorrenti: Curiosità (alimentata da anomalie visive), Socialità (inattività e volti noti ArcFace) e Autonomia/Riposo (tensione batteria). Al superamento della soglia 0.38, Marcus genera autonomamente eventi proattivi e apre la finestra di ascolto vocale bypassando il wake-word gating di 60s.
  * **Tre Nuove Skill Biometriche e Sociali:**
    1. *Intelligent Person Following (`follow_person_skill.py`):* Inseguimento fluido dell'utente con blocco biometrico ArcFace (nessun cambio target se un'altra persona incrocia il campo visivo) e anticipazione cinematica della torsione del busto (rallenta preventivamente se l'utente si sta voltando verso il robot).
    2. *Barge-In Visivo e Puntamento 3D (`visual_pointing_skill.py` / `visual_gesture_pointing_engine.py`):* Riconoscimento a bassa latenza su Pose dei gesti critici: palmo aperto = hard stop immediato dei motori e interrupt conversazione; pollice in su = conferma silenziosa RPE; puntamento 3D del braccio ("Guarda lì") = calcolo raggio 3D proiettato verso la scena per analisi ROI con Qwen2-VL o Gemini.
    3. *Teoria della Mente e Sicurezza Anticaduta (`social_context_skill.py` / `theory_of_mind_engine.py`):* Classificazione della postura e sguardo dell'utente: postura chinata al banco da lavoro attiva la modalità `DO_NOT_DISTURB` (attenuazione volume TTS e inibizione proattività); rilevamento caduta a terra (`FALL_EMERGENCY`) attiva un protocollo di emergenza locale autonomo al 100% (allarme vocale ad alto volume, disarmo immediato della cinematica).
  * **Salvaguardia Vita Utile LiDAR RPLIDAR C1 (FM-BIO-005):**
    - Spegnimento controllato del motore laser ToF anche fuori dalla base di ricarica durante stazionamenti prolungati (>45s) senza intenzione di navigazione.
    - Thread `StandbyTFKeepalive` a 1.0 Hz su `map -> odom` per evitare timeout in `bt_navigator`.
    - Handshake a 5 fasi (Wake-Before-Move) con AMCL `/request_nomotion_update` prima di consentire qualsiasi moto.

### Sprint 6: Embedding Locali offline (Medio termine)
* **Obiettivo:** Eseguire `all-MiniLM-L6-v2` in formato ONNX ottimizzato localmente sulla CPU host tramite ONNX Runtime.
* **Funzionalità:** Permettere a Marcus di memorizzare e cercare nel proprio database di ricordi (RAG) in modo completamente offline senza dipendere dalle API Gemini cloud.

### Sinergia Multimodale (Lungo termine)
* **Obiettivo:** Fondere face embedding + speaker embedding in un punteggio di confidenza biometrico unico per prevenire spoofing ed impersonificazioni.

---

## 🛡️ Governance & Auto-Evoluzione con Antigravity

Per consentire l'evoluzione autonoma del codice di Marcus direttamente a bordo del Raspberry Pi 5 tramite l'agente **Antigravity (Gemini 3.8)**, l'architettura è regolata dalla suite di **Schede Tecniche di Sviluppo e Sicurezza** ([/docs/specs/INDEX_SCHEDE_TECNICHE.md](file:///c:/Users/lsuffia/OneDrive%20-%20BRUGOLA%20OEB%20INDUSTRIALE%20SPA/Documents/robopy/antigravity/docs/specs/INDEX_SCHEDE_TECNICHE.md)):
* 🔴 **Zona Rossa (Hard Constraints):** Vincoli fisici, limiti termici/elettrici, arresto nodi pre-build, compilazione sequenziale `colcon build -j1`, divieto STVL 3D e soglie BMS a 9.85V (shutdown)/10.15V (docking)/10.40V (ECO) inviolabili dall'agente. Zero forzature consentite sul robot.
* 🟢 **Zona Verde (Auto-Evolution):** Ottimizzazione autonoma di algoritmi interni, tuning iperparametri entro intervalli validati, prompt engineering TRINITY, caching e test unitari.
* 🟡 **Zona Gialla (Human Gate):** Modifiche a contratti ROS 2 (topics, services, action messages), pinout hardware o modelli compilati HEF, che richiedono approvazione umana esplicita.

---

## 🗣️ Dialogo Tecnico, Accesso Documentale & Creazione Skill con Feedback Vocale

Marcus può dialogare in linguaggio naturale con l'utente su qualsiasi aspetto della propria ingegneria:
1. **Accesso alla Documentazione Completa (`RobotDocumentationService` & `ConsultDocumentationSkill`):**
   * *DFMEA:* L'utente può chiedere *"Marcus, cosa dice la FMEA sui motori?"* o *"Quali sono i guasti con RPN più alto?"* ed ottenere una risposta immediata e dettagliata.
   * *ECO Storici:* *"Quali modifiche hai fatto in autonomia?"* Marcus recupera gli Engineering Change Order registrati con firma `🤖 Generata autonomamente da Marcus`.
   * *Schede Tecniche & Regole:* *"Quali sono i vincoli di Zona Rossa per la navigazione?"* o *"Cosa prevede la SPEC-05 sul budget dei token?"*.
   * *Lesson Learned:* *"Cosa abbiamo imparato sul campionamento audio a 16kHz?"*.
   * *File di Configurazione:* Marcus può leggere e spiegare qualsiasi file di codice o configurazione nel workspace (con divieto assoluto e perimetrale di aprire `.env` o `secrets.yaml`).
2. **Dialogo On-Demand con Antigravity (`ConsultAntigravitySkill`):**
   * Dicendo *"Marcus, chiedi ad Antigravity un parere su questa funzione"* o *"Cosa pensa Antigravity di questo errore?"*, Marcus apre una sessione di consultazione con Gemini 3.8 con extended thinking e spiega all'utente l'analisi tecnica fornita da Antigravity, come un collega che consulta uno specialista senior.
   * Rispetto rigoroso della quota a 4 ore (soglia 90%) per non esaurire il budget.
3. **Osservabilità Real-Time della Creazione Skill (`CreaSkill`):**
   * Quando l'utente chiede di creare o apprendere una nuova abilità (*"Marcus, crea una skill per controllare il meteo"*), il robot avvia la pipeline e comunica vocalmente e in tempo reale all'utente cosa sta accadendo:
     - *"Sto analizzando la tua richiesta per definire l'architettura della skill..."*
     - *"Ho aperto una sessione con Antigravity. Sta elaborando il codice Python con Gemini 3.8..."*
     - *"Antigravity ha completato la bozza. Ora eseguo la verifica di sicurezza statica AST..."*
     - *"Verifica superata. Procedo con il collaudo in sandbox simulata ROS..."*
     - *(Se c'è un intoppo):* *"Nel collaudo sandbox è emerso un problema (...). Sto chiedendo ad Antigravity di correggere la bozza..."*
     - *(Se la quota è satura al 90%):* *"Abbiamo raggiunto il 90% della quota token per questa sessione. Ho salvato il lavoro e lo riprenderò appena possibile."*
     - *"Fantastico! Il collaudo ha avuto successo ed ho registrato la nuova abilità nel mio sistema."*
   * In qualsiasi momento l'utente può chiedere: *"Marcus, a che punto è la creazione della skill?"* o *"Cosa sta facendo Antigravity?"* ed ottenere un aggiornamento istantaneo.
4. **Memoria Autobiografica Continua:**
   * Ogni skill creata o successo evolutivo viene fissato sia in `docs/evolution/evolution_journal.md` che nella tabella SQLite `episodes` e `semantic_facts` di MAG, permettendo a Marcus di ricordare e raccontare con autentico senso di continuità la propria storia e il proprio percorso di auto-miglioramento.
5. **Project Autopoiesis (Data Mining con Idle Gating e Auto-Miglioramento Continuo):**
   * *Data Mining Misurato (`MarcusDataMiner`):* Raccolta passiva di telemetria a 0.1 Hz (cross-track error, jitter angolare, recovery count, RAM/CPU) con **idle gating categorico: a navigazione spenta e robot fermo, la raccolta è completamente sospesa**, azzerando usura SSD e carico CPU. Buffer limitato a 60 campioni (10 minuti di moto effettivo) e flush transazionale batch su SQLite WAL su SSD.
   * *Selezione Autonoma Quotidiana (Daily Focus Anti-Duplicazione & Planning):* Durante il `Nightly Dream Service` (ore 03:00), Marcus esclude i Failure Mode già analizzati negli ultimi 7 giorni ed estrae il tema ingegneristico più critico incrociando i colli di bottiglia telemetrici reali sul campo con i massimi RPN del database FMEA (`dfmea.yaml`). Redige un **Planning Dettagliato Formale** (`docs/evolution/plans/PLAN-*.md`) e opera una biforcazione di rischio `SPEC-00`: se in **🟢 Zona Verde** esegue la validazione autonoma in sandbox, se in **🔴/🟡 Zona Rossa o Gialla** imposta `READY_FOR_USER_REVIEW` senza alterare codice di produzione, pronto per essere verificato insieme all'utente. In caso di esaurimento quota/crediti, salva un checkpoint persistente per riprendere e completare automaticamente l'attività la notte successiva.
   * *Pipeline Multi-Modello Specializzata:* L'Orchestratore **Gemini 3.1 Pro** sviscera a fondo l'architettura di notte e scompone il problema in micro-task sequenziali; il Coder **Gemini 3.8 Flash** implementa e collauda il codice in sandbox con la massima efficienza di token.
6. **Interrogazione e Navigazione della Memoria (`QueryMemorySkill` & `MemoryInfoSkill`):**
   * *Ricerche Autobiografiche e Fatti:* Dicendo *"Marcus, accedi ai dati della memoria"*, *"Cosa ti ricordi?"*, o *"Cosa sai di me?"*, Marcus consulta istantaneamente il database autobiografico MAG (SQLite WAL) e la memoria vettoriale ChromaDB, restituendo a voce un riassunto naturale dei ricordi e delle interazioni recenti, e mostrando il dettaglio formattato su Foxglove Studio senza mai rimanere muto.


---

## 🚀 Guida Rapida Operativa: Comandi di Avvio & Sincronizzazione

### 1. Modalità Operative di Avvio sul Robot (`restart_hailo.sh` / `restart.sh`)

| Obiettivo | Comando da Terminale (su Pi 5) | Note Operative & Comportamento |
| :--- | :--- | :--- |
| **Crea Mappa (SLAM)** | `./restart_hailo.sh --slam` *(o `./restart.sh`)* | Avvia RTAB-Map SLAM 3D/2D con ICP a 360° e loop closure DBoW3. Autorità TF `map -> odom` su RTAB-Map. Salva il grafo su `/mnt/ssd/rtabmap.db`. |
| **Salva Mappa 2D** | `./scripts/save_map.sh [nome_mappa]` | Esporta `/map` in `/mnt/ssd/maps/<nome_mappa>.yaml` e `.pgm` via `map_saver_cli` di Nav2. |
| **Naviga (Mappa Statica)** | `./restart_hailo.sh --amcl --map=/mnt/ssd/maps/<nome>.yaml` | **Opzione A (FM-NAV-030):** Attiva AMCL (10 Hz) e Map Server per localizzazione su mappa nota. RTAB-Map disattiva `publish_tf` e salvataggio incrementale, mantenendo attive la sicurezza 2.5D, prevenzione scale e memorie TRINITY senza conflitti TF REP-105. |

### 2. Sincronizzazione & Auto-Aggiornamento del Codice (`sync_marcus.sh` / `deploy_and_restart.ps1`)

La sincronizzazione tra macchina di sviluppo (PC) e robot (Raspberry Pi 5) è gestita in sicurezza dallo script `./sync_marcus.sh` (Linux/WSL) e da `scripts/deploy_and_restart.ps1` (PowerShell nativo su Windows):
* **SSH Multiplexing (ControlMaster):** Una sola richiesta di password SSH per tutta la sessione.
* **Anti-Flattening Guard (Back-Sync Robot ➔ PC):** Recupera preventivamente dal robot le abilità generate dall'IA (`skills/`), i log, i registri evolutivi (`docs/evolution/`) e la DFMEA (`fmea/dfmea.yaml`), impedendo che una modifica da PC cancelli il lavoro autonomo di Marcus.
* **Forward-Sync Protetto (PC ➔ Robot):** Utilizza il flag `-u` (`--update`) per sincronizzare solo i file più recenti.
* **Python Hot-Swap Istantaneo & Symlink Canonici (FM-SYS-010):** Sincronizza `nodes/`, `robot_ai/` e `launch/` direttamente nella directory sorgente e assicura tramite `ln -sfn` che `install/robopy_controller/lib/python3.11/site-packages/robopy_controller/` punti direttamente ai sorgenti attivi. Questo elimina permanentemente il rischio di versioni orfane o statiche duplicate e garantisce l'applicazione istantanea al 100% di ogni modifica al riavvio del nodo.
* **Windows One-Click Deploy:** Da PowerShell, eseguire `.\scripts\deploy_and_restart.ps1` per sincronizzare, eseguire l'hot-swap in `/mnt/ssd/robopy_controller_host/` e riavviare l'intero stack robot in modalità headless.

### 3. Palestra Cognitiva & Digital Twin 3D in Gazebo Harmonic (`robot_simulation`)

Per collaudare e far evolvere Marcus su PC Windows (anche senza NPU Hailo-10H fisica) in un appartamento multi-stanza (`marcus_smart_home.sdf`) o nei mondi progressivi con umani virtuali che parlano e interagiscono con lui:
* **Mondi Progressivi di Navigazione:**
  - `world_01_simple_room.sdf`: Stanza quadrata 6x6 m per test base di allineamento e pianificazione.
  - `world_02_medium_apartment.sdf`: Appartamento multi-vano con corridoi e passaggi porta stretti ($0.85\text{ m}$).
  - `world_03_extreme_labyrinth.sdf`: Labirinto estremo per stress test del planner e controller Nav2 in presenza di bivi e trappole a U.
  - `marcus_smart_home.sdf`: Casa completa arredata con dislivelli scale, attori umani virtuali e docking station.
* **Avvio Completo in WSL2 (Ubuntu 24.04 + ROS 2 Jazzy + Gazebo Harmonic):**
  ```bash
  bash /mnt/d/LUCA/robopy/robot_simulation/scripts/start_gazebo_marcus.sh
  ```
* **Emulatore NPU Hailo-10H (`hailo_digital_twin_node.py`):** Simula YOLOv8s, Pose 17-keypoints COCO, biometria facciale SCRFD + ArcFace 512-dim L2, NetVLAD 4096-dim e Sorpresa Spaziale 3D (`/vision/spatial_anomaly`).
* **Autonomia Biomimetica (`intrinsic_motivation_and_reward_engine.py`):** Marcus esplora e interagisce mosso da **Curiosità Epistemica**, **Ricompense Dopaminergiche (RPE)** con riassorbimento sinaptico ed Efficacy Audit di Shannon $H(A)$ (`FM-COG-001`), **Socialità & Teoria della Mente** (inibizione dell'85% in `DO_NOT_DISTURB`) e **Istinti di Sopravvivenza** (barriera scale $>15\text{ cm}$, homing alla cuccia a $\le 10.15\text{ V}$, Amigdala Low-Road Hijack), isolando ogni ricordo sintetico nella `ShadowMemorySandbox` (`FM-SIM-001`).
* **Suite di Validazione Automatica (25 Test in $< 1.5\text{ s}$ su Windows o WSL):**
  ```powershell
  # Esecuzione immediata con batch script
  .\run_sim_tests.bat

  # Oppure tramite uv run diretto
  & "$HOME\.local\bin\uv.exe" run --python 3.11 --with pytest --with numpy --with pyyaml --with httpx python -m pytest test/sim/ -v
  ```

### 4. Arbitraggio Vocale Unico, Percezione Sociale & Voce Naturale (`DialogueArbiter`)
* **Gerarchia Opzione A:** Quando la connettività è `ONLINE`, **Gemini Live** detiene il turno vocale ed esegue il dialogo naturale bidirezionale; **Local Qwen (Hailo-10H NPU)** interviene esclusivamente come cervello vocale in modalità `DEGRADED`/`OFFLINE_LOCAL` oppure per **Fast-Path Stop `< 10 ms`**, impedendo risposte simultanee duplicate.
* **Finestra Vocale Controllata & Telemetria `turn_id`:** Tutti i turni emettono eventi tracciati in `logs/dialogue_trace.jsonl`; la finestra di follow-up post-risposta (`8.0s`) usa esclusivamente clock `time.monotonic()` e si chiude su utenti disimpegnati (`DISENGAGED`) o stati `DO_NOT_DISTURB`.
* **Memoria Condivisa & Proattività Sociale:** Gemini Live riceve al connect il digest TRINITY compatto (`<= 2500` token) e sincronizza ogni turno completato in MAG SQLite. Messaggi proattivi e alert email/enrollment passano in coda su `DialogueArbiter` e rispettano `/engagement/status`, `/marcus/social_context/tom_state` e `/identity/active_person` (attenuazione volume `0.65x` in DND).
* **Sintesi Offline Naturale & VLM Protetta:** `PiperTTSClient` (`16kHz -> 24kHz`) funge da voce offline prioritaria prima di `gTTS`; i tool lunghi emettono backchannel `< 300ms`; `/hailo/vlm/ask_question` è protetto da guardia termica `< 80°C`.

### 5. Architettura Meccanica, Modelli 3D Modulari V2 & Stampa 3D
* **Progetto CAD Modulare V2 (`hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/`):** `63` file `.sc` singoli univoci (`30` parti stampabili, `14` moduli commerciali, `19` viteria/inserti/distanziali), `5` sotto-assiemi (`SUB_01..05`) e l'assieme generale completo da **`321`** occorrenze (`244 × 244 × 295 mm`, `open_bodies_skipped=0`).
* **Manuale & Tavole 2D Native SolidCraft:** Documentazione meccanica completa in [`docs/hardware/MARCUS_3D_MODELS_ARCHITECTURE.md`](docs/hardware/MARCUS_3D_MODELS_ARCHITECTURE.md), distinta acquisti in [`docs/hardware/MARCUS_BOM_ACQUISTI_E_SPECIFICHE_3D.md`](docs/hardware/MARCUS_BOM_ACQUISTI_E_SPECIFICHE_3D.md), libretto [`Libretto_Montaggio_Marcus_V2.pdf`](hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Libretto_Montaggio_Marcus_V2.pdf) e tavole 2D ISO A3 con distinta base e pallinatura.
* **Stampa 3D Elegoo Centauri Carbon + Canvas (`ver_2/`):** Profili ottimizzati per ugello `0.4 mm`, PLA Nero, riempimento Giroide `25%`, `4` pareti e posizionamento anti-esclusione (`6.04 mm` di margine), con governance vincolante in [`docs/specs/SPEC-08_mechanical_cad_and_hardware.md`](docs/specs/SPEC-08_mechanical_cad_and_hardware.md) e tracciamento DFMEA dedicato (`FM-MECH-001..014`).




