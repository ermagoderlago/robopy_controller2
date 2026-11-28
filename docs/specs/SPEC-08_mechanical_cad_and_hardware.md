# 🛠️ SPEC-08: Meccanica, CAD 3D Modulare (SolidCraft V2) & Hardware Strutturale

## 1. Identificazione e Scopo
- **ID Specifica:** `SPEC-08`
- **Ambito:** Progettazione CAD 3D modulare in SolidCraft (`.sc`), parti stampabili in FDM, inviluppi geometrici dell'hardware commerciale di bordo, viteria/inserti a caldo in ottone, tavole tecniche 2D ISO A3 (`drawing.create` / DXF), libretto di montaggio e profili di slicing per **Elegoo Centauri Carbon + Canvas** (ugello `0.4 mm`, Elegoo Slicer `1.5.3.5`).
- **Repository CAD & Documentazione:**
  - Architettura e mappa file 3D: [`docs/hardware/MARCUS_3D_MODELS_ARCHITECTURE.md`](../hardware/MARCUS_3D_MODELS_ARCHITECTURE.md)
  - Distinta acquisti, link & quote calibrate: [`docs/hardware/MARCUS_BOM_ACQUISTI_E_SPECIFICHE_3D.md`](../hardware/MARCUS_BOM_ACQUISTI_E_SPECIFICHE_3D.md)
  - Modelli `.sc` modulari (`63` parti univoche, `5` sotto-assiemi, `1` assieme generale `321` occorrenze): [`hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/)
  - File di stampa verificati (`ver_2` — STL, `.3mf`, `.gcode.3mf`, preset JSON): [`hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/`](../../hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/)
- **Hardware Diretto:** Scocca modulare in PLA / PETG / TPU 95A (`244 × 244 × 295 mm`), `2×` Motori JGB37-520 con ruote `Ø 67 × 26 mm`, ruota folle **A.V.O. `Cat.EN220 D.040`** (`Ø 40 × 15 mm`, `H = 54 mm`), driver Waveshare ESP32, `3×` pacchi BMS 18650 (torre verticale su `8×` distanziali M3×25), `2×` Step-Down XL4016, `2×` Hub USB 3.0 Yahboom, Raspberry Pi 5 + Hailo-10H AI HAT+, SSD NVMe USB-C, Luxonis OAK-D Lite (su gimbal tilt 4-barre SG90), Seeed ReSpeaker Lite 2-Mic (guscio acustico 3 strati), `2×` HC-SR04P, `2×` micro-servi SG90 9g, SLAMTEC RPLIDAR C1M1.
- **DFMEA Correlati:** `FM-MECH-001`..`FM-MECH-014` (`fmea/dfmea.yaml`), `FM-MOT-001..012`, `FM-VIS-003`, `FM-NAV-018`.

---

## 2. Architettura Meccanica & Stratificazione Verticale

```mermaid
graph BT
    L0["Z = 0.0..38.5 mm — SUB_01: Base Telaio 244x244, Motori JGB37, Waveshare ESP32, Cassa Audio"] --> L1["Z = 54..115 mm — SUB_02: Ruota Folle AVO D.040 (Y=+78), Piano 1, 2x Step-Down, Torre 3x BMS"]
    L1 --> L2["Z = 115..198 mm — SUB_03: Piano 2 Hub USB3 Stack, Piano 3 RPi5 + Hailo-10H + SSD USB-C"]
    L2 --> L3["Z = 128..217 mm — SUB_04: Staffa Frontale, ReSpeaker +12 deg (3 strati), Gimbal OAK-D SG90 (-25/+35 deg)"]
    L3 --> L4["Z = 4.5..286 mm — SUB_05: Corazza Beskar 244x244, Elmo Ant/Post, 2x HC-SR04P, Antenna SG90, RPLIDAR C1"]
```

---

## 3. 🔴 ZONA ROSSA (Inviolabili - NO AUTONOMOUS TOUCH)

Qualsiasi modifica autonoma che rilassi o violi uno dei seguenti vincoli fisici di stampabilità, sicurezza elettrica, ottica o integrità hardware è **severamente vietata**.

| Vincolo Fisico / Meccanico | Valore / Regola Inviolabile | Rischio Ingegneristico | DFMEA |
| :--- | :--- | :--- | :--- |
| **Impronta Massima di Stampa & Zona Esclusione** | Max **`244.0 × 244.0 mm`** con **smussi a 45° da `26.0 mm`**; luce minima dalla zona esclusione Centauri Carbon (`246×0..256×20`) **`>= 6.04 mm`**; usare `no_brim` sulla Base | Collisione meccanica testina / allarme zona di esclusione Elegoo Slicer | `FM-MECH-001`, `FM-MECH-012` |
| **Integrità Geometrica SolidCraft (Manifold)** | **`open_bodies_skipped == 0`** su tutte le 63 parti e sugli assiemi; vietato esportare STL/3MF con facce aperte o shell non chiuse; schizzi e geometrie di costruzione nascosti | Corruzione mesh nello slicer, slicing incompleto o occlusione ottica in render/CAD | `FM-MECH-002` |
| **Profondità Viti `SLAMTEC RPLIDAR C1`** | Presa filettata massima nel corpo LiDAR **`<= 4.0 mm`** (usare `4× M2.5×8 ISO 7380` ➔ presa reale **`3.8 mm`** su piastra da `4.2 mm`) | Perforazione PCB interno o interferenza con il gruppo rotante ottico LiDAR | `FM-MECH-005` |
| **Profondità Viti `OAK-D Lite` (VESA-75)** | Presa massima VESA-75 posteriore **`<= 5.5 mm`** (usare `2× M4×10 ISO 7380` attraverso piastra da `4.5 mm`) | Danneggiamento PCB o sensori stereo interni della OAK-D Lite | `FM-MECH-008` |
| **Assenza Ostruzioni Ottiche (LiDAR & OAK-D)** | Piano laser `RPLIDAR C1` a `Z = 272.5..286.0 mm` completamente sgombro a 360° (punta massima Antenna SX `Z <= 244 mm`, gap verticali `>= 28.5 mm`); visiera anteriore e schizzi liberi davanti alle lenti `OAK-D Lite` | Zone cieche 360° in SLAM/Nav2 o falsi ostacoli vicini nella depth map | `FM-MECH-002`, `FM-MECH-010` |
| **Isolamento & Fissaggio Torre Batteria 3S** | Mantenere distanza di sicurezza sotto i PCB BMS (`8 mm` piedini + `4 mm` componenti retro) e serrare tutti gli `8×` distanziali ottone `M3×25 F-F` con relative viti | Cortocircuito celle Li-ion 18650 3S2P o distacco meccanico durante urti/frenate | `FM-MECH-011` |
| **Posizione Ruota Folle A.V.O. `D.040`** | Interasse longitudinale rispetto ai motori (`MOTOR_Y = -55.0 mm`, `CASTER_Y = +78.0 mm`, passo **`133.0 mm`**); diametro pozzetto base **`Ø 82.0 mm`** | Ribaltamento posteriore in retromarcia o blocco meccanico della forcella girevole a 360° | `FM-MECH-003` |
| **Igiene File Repository & Slicer** | Assenza di BOM UTF-8 (`\xEF\xBB\xBF`) nei file script/JSON; escludere `hardware/` dal `sync_marcus.sh` verso Pi 5 (`4 GB` RAM / SSD runtime) | Errore parser su Pi 5 o spreco spazio SSD runtime del robot | `FM-SYS-002` |

---

## 4. 🟢 ZONA VERDE (Auto-Evolution - MIGLIORAMENTO AUTONOMO CONSENTITO)

L'agente Antigravity può intervenire autonomamente nel rispetto della Zona Rossa e delle interfacce meccaniche validate:

| Area di Miglioramento | Azioni Consentite | Vincoli & Criteri di Accettazione |
| :--- | :--- | :--- |
| **Documentazione, Tavole 2D & Render** | Aggiornamento viste/pallinature `TAV_01..06`, DXF, libretto di montaggio PDF/MD, render ISO | `drawing.check findings == 0`; file leggibili e senza `.bak` residui |
| **Tuning Profili Elegoo Slicer** | Ottimizzazione velocità, ordine pareti, *pressure advance*, temperatura ugello PLA/PETG dentro il range costruttore | Mantenere per base/piastre portanti: ugello `0.4 mm`, `wall_loops >= 4`, riempimento `gyroid >= 25%`, `no_brim` se impronta `>= 240 mm` |
| **Nervature Non Strutturali & Passacavi** | Piccoli raccordi, smussi estetici o guide cavi che non alterano fori di fissaggio, quote Z critiche o inviluppi ottici | Rieseguire `inspect.interference` (`open_bodies_skipped == 0`) su assieme interessato |
| **Allineamento DFMEA / Lesson / ECO** | Aggiunta e aggiornamento voci `FM-MECH-*`, esecuzione `python fmea/calculate_and_report_fmea.py`, redazione lezioni/ECO | Rispetto regola Override Severità (`S >= 9 -> REVISION_MANDATORY`) senza abbassare `S` arbitrariamente |

---

## 5. 🟡 ZONA GIALLA (Human-in-the-Loop - APPROVAZIONE UMANA OBBLIGATORIA)

Le seguenti modifiche alterano interfacce fisiche, viteria acquistata o cinematica software e richiedono approvazione esplicita dell'utente prima di esportare STL/G-code definitivi:

1. **Modifica Diametri Fori Pilota Inserti a Caldo:** es. stringere i `10` fori `M2.5` da `Ø 3.5 mm` (Ruthex `RX-M2.5×5.7`) a `Ø 3.1 mm` (kit `HAOYULUO OD 3.5 mm`). Richiede verifica del kit fisico acquistato (`FM-MECH-004`).
2. **Modifica Quote Cartucce Pogo Magnetici (`C-C1-09 6P`):** rigenerazione di `Inserto_Pogo_Robot` / `Inserto_Pogo_Base` se la misura al calibro differisce da `26.0 × 6.5 × 5.5 mm` (`FM-MECH-014`).
3. **Cambio Materiale Strutturale su Parti Calde:** transizione da PLA Nero a **PETG / ASA** per `PRT_09_Piano_1_Potenza.sc` (vicino Step-Down XL4016), `PRT_12_Piano_3_Batteria_Compute.sc` (sotto RPi5/Hailo-10H) e `PRT_01_Base_Telaio_244x244.sc` (`FM-MECH-006`).
4. **Allineamento Parametrico Cinematico `SPEC-01` / URDF ↔ CAD V2:** aggiornamento nel codice ROS 2 (`waveshare_motor_driver.py`, `nav2_params`, `urdf/`) del diametro ruote (`Ø 67 mm` vs `65 mm`), carreggiata reale CAD (`~210 mm` centro-ruote `X = ±75` + mozzo vs `145 mm` in `SPEC-01`) e footprint `244 × 244 mm` (`FM-MECH-013`).
5. **Variazione Gravità (`Severity`) in `fmea/dfmea.yaml`:** come da `SPEC-00`, la variazione della severità sui failure mode è soggetta a validazione umana.

---

## 6. Procedura di Verifica & Non-Regressione CAD / Stampa / DFMEA

Ogni modifica ai file `.sc`, ai preset slicer o alla documentazione meccanica deve superare le verifiche applicabili:

```powershell
# 1. Verifica integrità B-Rep SolidCraft e assenza corpi aperti (esempio sulla Base)
D:\LUCA\programmi\Solidcraft\solidcraft-cli.exe check "d:\LUCA\robopy\hardware\cad_3d_v2\Progetto_CAD_Modulare_V2\01_Parti_Stampabili\PRT_01_Base_Telaio_244x244.sc"

# 2. Verifica slicing CLI su Elegoo Slicer 1.5.3.5 (exit code 0, assenza errori bloccanti)
& "D:\Program Files\ElegooSlicer\elegoo-slicer.exe" --slice 0 --export-3mf "<out.gcode.3mf>" "<in.3mf>"

# 3. Ricalcolo deterministico DFMEA & Report Esecutivo (obbligatorio dopo ogni modifica meccanica)
uv run --with pyyaml python fmea/calculate_and_report_fmea.py

# 4. Verifica assenza BOM UTF-8 e test contratti documentali/sync
uv run --with pytest --with pyyaml --with numpy --with httpx python -m pytest tests/test_robot_documentation_and_dialogue.py tests/test_npu_arbitration_and_dream_fixes.py -v
```
