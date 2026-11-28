# 📐 Marcus V2 — Architettura & Mappa Repository Modelli 3D CAD, Tavole 2D & Stampa

> **Guida Strutturale per Antigravity & Collaboratori:** Questo documento descrive dove risiedono tutti i file 3D modulari di **Marcus**, come sono organizzati i `63` modelli univoci, i `5` sotto-assiemi (`321` occorrenze), le tavole 2D e i profili di stampa, e **impone il protocollo obbligatorio di tracciamento** (`SPEC-08` + `DFMEA` + `Lessons` + `ECO`) per qualsiasi modifica meccanica.

---

## 1. Struttura delle Directory nel Repository

```text
robopy/
├── docs/
│   ├── specs/
│   │   ├── SPEC-08_mechanical_cad_and_hardware.md   <-- LEGGERE OBBLIGATORIAMENTE PRIMA DI MODIFICARE CAD/3D
│   │   └── SPECS_ROUTING.yaml                       <-- Instradamento automatico verso SPEC-08
│   ├── hardware/
│   │   ├── MARCUS_3D_MODELS_ARCHITECTURE.md         <-- Questo documento (Mappa 3D per Antigravity)
│   │   └── MARCUS_BOM_ACQUISTI_E_SPECIFICHE_3D.md   <-- Distinta acquisti Amazon/AliExpress & quote CAD
│   ├── lessons/mechanical_cad_3d.md                 <-- Lezioni apprese su SolidCraft, slicer, interferenze
│   ├── ecos/mechanical_cad_ecos.md                  <-- Registro ECO modifiche meccaniche/3D
│   └── improvements/IMP-MECH-001_mechanical_cad_hardening.md
├── fmea/
│   ├── dfmea.yaml                                   <-- Contiene sezione dedicata Mechanical/CAD-3D (FM-MECH-001..014)
│   ├── calculate_and_report_fmea.py                 <-- Genera sezione meccanica dedicata nel report esecutivo
│   └── FMEA_EXECUTIVE_REPORT.md
└── hardware/                                        <-- Esclusa da sync_marcus.sh verso SSD Pi 5
    └── cad_3d_v2/
        ├── Progetto_CAD_Modulare_V2/                <-- 87 file (95.52 MB)
        │   ├── 01_Parti_Stampabili/                 <-- 30 file .sc (MRC-PRT-001..030)
        │   ├── 02_Parti_Commerciali/
        │   │   ├── Elettronica_e_Meccanica/         <-- 14 file .sc (MRC-COM-001..014)
        │   │   └── Viteria_e_Inserti/               <-- 19 file .sc (inserti Ruthex, viti DIN912/ISO7380, distanziali)
        │   ├── 03_Assiemi/                          <-- 5 Sotto-assiemi (SUB_01..05) + Assieme_Generale_Marcus.sc
        │   └── 04_Disegni_2D_e_Manuale/
        │       ├── Libretto_Montaggio_Marcus_V2.pdf <-- Manuale completo illustrato PDF
        │       ├── Libretto_Montaggio_Marcus_V2.md  <-- Versione Markdown
        │       ├── Tavole_2D_Montaggio_Viteria_Marcus_V2.pdf <-- Fascicolo unico 6 tavole ISO A3
        │       ├── Tavole_2D/                       <-- TAV_01..06 PNG (300 DPI), TAV_06 Schema .sc, DXF Base
        │       └── Render_3D_Fasi/                  <-- 6 render isometrici delle fasi di montaggio
        └── stampa_3d_elegoo_centauri_carbon/
            └── ver_2/                               <-- File slicing Elegoo Slicer 1.5.3.5 (Base verificata)
```

---

## 2. Protocollo Obbligatorio di Modifica CAD / Meccanica (Book-to-Skill V2)

Ogni intervento su file `.sc`, `.stl`, `.3mf`, `.dxf`, profili slicer o componenti hardware **DEVE** seguire rigorosamente questo ciclo:

1. **Pre-lettura Obbligatoria:** aprire [`SPEC-08_mechanical_cad_and_hardware.md`](../specs/SPEC-08_mechanical_cad_and_hardware.md) e verificare i vincoli di **🔴 Zona Rossa**, **🟢 Zona Verde** e **🟡 Zona Gialla**.
2. **Audit DFMEA:** ispezionare le voci `FM-MECH-*` in [`fmea/dfmea.yaml`](../../fmea/dfmea.yaml) e l'indice [`fmea/IMPROVEMENT_INDEX.yaml`](../../fmea/IMPROVEMENT_INDEX.yaml) (`IMP-MECH-001`).
3. **Esecuzione Controllata:** in **SolidCraft CLI** (`solidcraft-cli.exe`), eseguire i comandi **uno alla volta** con `SOLIDCRAFT_GPU=cpu` su macchine con ~7 GB RAM, verificare `open_bodies_skipped == 0`, `drawing.check findings == 0` e nessuna interferenza strutturale imprevista; per la stampa, testare lo slicing CLI su **Elegoo Slicer 1.5.3.5**.
4. **Tracciamento Obbligatorio:**
   - Aggiornare [`docs/lessons/mechanical_cad_3d.md`](../lessons/mechanical_cad_3d.md) con ogni specificità hardware/slicer scoperta.
   - Registrare un nuovo ECO in [`docs/ecos/mechanical_cad_ecos.md`](../ecos/mechanical_cad_ecos.md).
   - Aggiornare `fmea/dfmea.yaml` (`FM-MECH-*`) ed eseguire `uv run --with pyyaml python fmea/calculate_and_report_fmea.py` per aggiornare [`fmea/FMEA_EXECUTIVE_REPORT.md`](../../fmea/FMEA_EXECUTIVE_REPORT.md).
   - Includere il blocco `[COGNITIVE_CHECK]` nella risposta finale.

---

## 3. Indice Assiemi, Documentazione e File di Stampa

| Livello | File Principale | Contenuto & Ruolo | Tavola 2D / Output |
| :--- | :--- | :--- | :--- |
| **Assieme Generale** | [`Assieme_Generale_Marcus.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/Assieme_Generale_Marcus.sc) | Master 3D completo (`5` sotto-assiemi, **`321`** occorrenze foglia, `open_bodies_skipped=0`) | [`TAV_06_Assieme_Generale_Marcus_V2.png`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_06_Assieme_Generale_Marcus_V2.png) via [`TAV_06_Assieme_Generale_Schema.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_06_Assieme_Generale_Schema.sc) |
| **Fase 1 (`SUB_01`)** | [`SUB_01_Gruppo_Base_Motori_Audio.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/SUB_01_Gruppo_Base_Motori_Audio.sc) | `57` occ. (`10` codici BOM): Base `244×244`, `2×` JGB37, Waveshare ESP32, Mini Cassa Audio, `4` Colonne L1 + `2` Colonne Caster | [`TAV_01_Montaggio_Base_Motori_Audio.png`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_01_Montaggio_Base_Motori_Audio.png) + [`Base_Telaio_244x244_Ingombri_2D.dxf`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/Base_Telaio_244x244_Ingombri_2D.dxf) |
| **Fase 2 (`SUB_02`)** | [`SUB_02_Gruppo_RuotaFolle_Piano1_Batterie.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/SUB_02_Gruppo_RuotaFolle_Piano1_Batterie.sc) | `62` occ. (`12` codici BOM): Supporto + Ruota A.V.O. `EN220 D.040`, Piano 1, `2×` Step-Down XL4016, Torre `3×` BMS 18650 con `8×` distanziali M3×25 | [`TAV_02_Montaggio_RuotaFolle_Piano1_Batterie.png`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_02_Montaggio_RuotaFolle_Piano1_Batterie.png) |
| **Fase 3 (`SUB_03`)** | [`SUB_03_Gruppo_Piano2_Piano3_Compute.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/SUB_03_Gruppo_Piano2_Piano3_Compute.sc) | `83` occ. (`17` codici BOM): Colonne L2/L3, Piano 2, `2×` Hub USB 3.0 Yahboom impilati, Piano 3, Raspberry Pi 5 + AI HAT+ Hailo-10H, Culla + SSD USB-C | [`TAV_03_Montaggio_Piano2_Piano3_Compute.png`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_03_Montaggio_Piano2_Piano3_Compute.png) |
| **Fase 4 (`SUB_04`)** | [`SUB_04_Gruppo_Sensori_Frontali_Gimbal_ReSpeaker.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/SUB_04_Gruppo_Sensori_Frontali_Gimbal_ReSpeaker.sc) | `44` occ. (`20` codici BOM): Staffa Frontale, Gimbal Tilt 4-barre SG90 (`-25°..+35°`) + OAK-D Lite, Guscio Acustico 3 strati + ReSpeaker Lite (`+12°`) | [`TAV_04_Montaggio_Gimbal_Camera_e_ReSpeaker.png`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_04_Montaggio_Gimbal_Camera_e_ReSpeaker.png) |
| **Fase 5 (`SUB_05`)** | [`SUB_05_Gruppo_Corazza_Elmo_Antenna_Lidar.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/SUB_05_Gruppo_Corazza_Elmo_Antenna_Lidar.sc) | `75` occ. (`19` codici BOM): Corazza `244×244`, Calotte Elmo Ant/Post, Diffusore `"M"` RGB, `2×` HC-SR04P, SG90 Antenna SX + Anello DX, Piattaforma + RPLIDAR C1 | [`TAV_05_Montaggio_Corazza_Elmo_Antenna_Lidar.png`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_05_Montaggio_Corazza_Elmo_Antenna_Lidar.png) |
| **Manuale Completo** | [`Libretto_Montaggio_Marcus_V2.pdf`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Libretto_Montaggio_Marcus_V2.pdf) | Libretto illustrato (`PDF` + [`.md`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Libretto_Montaggio_Marcus_V2.md)) + Fascicolo 6 tavole [`Tavole_2D_Montaggio_Viteria_Marcus_V2.pdf`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D_Montaggio_Viteria_Marcus_V2.pdf) | [`Render_3D_Fasi/`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Render_3D_Fasi/) |
| **Stampa Base (`ver_2`)** | [`01_Base_Telaio_244x244_CentauriCarbon_PLA_Nero_Gyroid25.3mf`](../../hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/01_Base_Telaio_244x244_CentauriCarbon_PLA_Nero_Gyroid25.3mf) | Progetto nativo Elegoo Slicer `1.5.3.5` (`.3mf`), STL, `.gcode.3mf` (`192` layer, `212.72 g`, `23 779 s`), preset JSON | [`README_Stampa_Base_ElegooSlicer_1535.md`](../../hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/README_Stampa_Base_ElegooSlicer_1535.md) |

---

## 4. Catalogo Completo delle 63 Parti Univoche

### 4.1 Parti Stampabili (`30` file in [`01_Parti_Stampabili/`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/))

| Codice BOM | File `.sc` | Descrizione | Materiale Rif. |
| :--- | :--- | :--- | :--- |
| `MRC-PRT-001` | [`PRT_01_Base_Telaio_244x244.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_01_Base_Telaio_244x244.sc) | Base Telaio Inferiore Piana `244×244 mm` (`Z = 0.0..38.5 mm`) | PLA Nero |
| `MRC-PRT-002` | [`PRT_02_Corazza_Inferiore_244x244.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_02_Corazza_Inferiore_244x244.sc) | Corazza Inferiore Monoblocco `244×244 mm` | PLA Grigio Antracite |
| `MRC-PRT-003` | [`PRT_03_Colonna_Inf_55p5mm.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_03_Colonna_Inf_55p5mm.sc) | Colonna Strutturale L1 `Ø12 × 55.5 mm` (`M3`, `4×`) | PLA Nero |
| `MRC-PRT-004` | [`PRT_04_Colonna_Caster_43p5mm.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_04_Colonna_Caster_43p5mm.sc) | Colonna Supporto Ruota Folle `Ø11 × 43.5 mm` (`M3`, `2×`) | PLA Nero |
| `MRC-PRT-005` | [`PRT_05_Supporto_Ruota_Folle_AVO.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_05_Supporto_Ruota_Folle_AVO.sc) | Piastra Supporto Ruota Folle A.V.O. `D.040` (`4× M4` + `4× M3`) | PLA Nero / PETG |
| `MRC-PRT-006` | [`PRT_06_Colonna_Med_47mm.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_06_Colonna_Med_47mm.sc) | Colonna Strutturale L2 `Ø11 × 47.0 mm` (`M3`, `4×`) | PLA Nero |
| `MRC-PRT-007` | [`PRT_07_Colonna_Sup_Ant_48mm.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_07_Colonna_Sup_Ant_48mm.sc) | Colonna Strutturale L3 Anteriore `Ø11 × 48.0 mm` (`M3`, `2×`) | PLA Nero |
| `MRC-PRT-008` | [`PRT_08_Colonna_Sup_Post_41mm.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_08_Colonna_Sup_Post_41mm.sc) | Colonna Strutturale L3 Posteriore `Ø11 × 41.0 mm` (`M3`, `2×`) | PLA Nero |
| `MRC-PRT-009` | [`PRT_09_Piano_1_Potenza.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_09_Piano_1_Potenza.sc) | Piano 1 Potenza e `2×` Step-Down XL4016 | PLA Nero / PETG |
| `MRC-PRT-010` | [`PRT_10_Piano_2_Batteria_Hub.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_10_Piano_2_Batteria_Hub.sc) | Piano 2 Batteria e Hub USB 3.0 | PLA Nero / PETG |
| `MRC-PRT-011` | [`PRT_11_Distanziale_Hub_21p4mm.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_11_Distanziale_Hub_21p4mm.sc) | Distanziale Stack Hub USB3 `Ø7.6 × 21.4 mm` (`M2.5`, `4×`) | PLA Nero |
| `MRC-PRT-012` | [`PRT_12_Piano_3_Batteria_Compute.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_12_Piano_3_Batteria_Compute.sc) | Piano 3 Raspberry Pi 5 + Hailo-10H + SSD USB-C | PLA Nero / PETG |
| `MRC-PRT-013` | [`PRT_13_Staffa_Camera_ReSpeaker.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_13_Staffa_Camera_ReSpeaker.sc) | Staffa Montanti Frontali + Supporto Servo Camera | PLA Nero / PETG |
| `MRC-PRT-014` | [`PRT_14_Culla_Tilt_OAKD_SG90.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_14_Culla_Tilt_OAKD_SG90.sc) | Culla Tilt Motorizzata OAK-D Lite (`-25°..+35°`) | PLA Nero / PETG |
| `MRC-PRT-015` | [`PRT_15_Rondella_Perno_Camera_SX.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_15_Rondella_Perno_Camera_SX.sc) | Rondella Fermo Perno Camera SX | PLA Nero / PETG |
| `MRC-PRT-016` | [`PRT_16_Leva_Culla_Camera.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_16_Leva_Culla_Camera.sc) | Leva Culla Camera D-Shaft DX | PLA Nero / PETG |
| `MRC-PRT-017` | [`PRT_17_Squadretta_Servo_Camera.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_17_Squadretta_Servo_Camera.sc) | Squadretta Servo SG90 Camera Tilt | PLA Nero / PETG |
| `MRC-PRT-018` | [`PRT_18_Biella_Tilt_OAKD.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_18_Biella_Tilt_OAKD.sc) | Biella Tirante Quadrilatero Camera OAK-D | PLA Arancione |
| `MRC-PRT-019` | [`PRT_19_Strato1_Guscio_Acustico_Esterno.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_19_Strato1_Guscio_Acustico_Esterno.sc) | Strato 1 Guscio Acustico Esterno ReSpeaker | PLA Nero / PETG |
| `MRC-PRT-020` | [`PRT_20_Strato2_Schiuma_Fonoassorbente.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_20_Strato2_Schiuma_Fonoassorbente.sc) | Strato 2 Inserto Schiuma Fonoassorbente | Schiuma EVA / TPU |
| `MRC-PRT-021` | [`PRT_21_Strato3_Culla_TPU_ReSpeaker.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_21_Strato3_Culla_TPU_ReSpeaker.sc) | Strato 3 Culla TPU ReSpeaker Lite | TPU 95A |
| `MRC-PRT-022` | [`PRT_22_Strato3_Baffle_Frontale_TPU.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_22_Strato3_Baffle_Frontale_TPU.sc) | Strato 3B Baffle Frontale TPU | TPU 95A |
| `MRC-PRT-023` | [`PRT_23_Diffusore_M_RGB_06mm.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_23_Diffusore_M_RGB_06mm.sc) | Diffusore Traslucido Logo M RGB (`0.60 mm`) | PLA Bianco Naturale |
| `MRC-PRT-024` | [`PRT_24_Culla_SSD_Esterno.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_24_Culla_SSD_Esterno.sc) | Culla Supporto SSD Esterno USB-C | PLA Nero |
| `MRC-PRT-025` | [`PRT_25_Calotta_Elmo_Anteriore.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_25_Calotta_Elmo_Anteriore.sc) | Calotta Elmo Anteriore Visiera & Logo `"M"` | PLA Grigio Antracite |
| `MRC-PRT-026` | [`PRT_26_Calotta_Elmo_Posteriore.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_26_Calotta_Elmo_Posteriore.sc) | Calotta Elmo Posteriore Servo Antenna | PLA Grigio Antracite |
| `MRC-PRT-027` | [`PRT_27_Piattaforma_Lidar_Aperta.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_27_Piattaforma_Lidar_Aperta.sc) | Piattaforma Aperta SLAMTEC RPLIDAR C1 | PLA Nero |
| `MRC-PRT-028` | [`PRT_28_Antenna_Espressiva_SX.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_28_Antenna_Espressiva_SX.sc) | Antenna Espressiva SX su Servo SG90 | PLA Nero |
| `MRC-PRT-029` | [`PRT_29_Punta_Antenna_Rossa_SX.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_29_Punta_Antenna_Rossa_SX.sc) | Punta Antenna Rossa SX | PLA Rosso / Arancio |
| `MRC-PRT-030` | [`PRT_30_Anello_Orecchio_DX_Rosso.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_30_Anello_Orecchio_DX_Rosso.sc) | Anello Estetico Rosso Orecchio DX | PLA Rosso / Arancio |

### 4.2 Parti Commerciali & Elettronica (`14` file in [`02_Parti_Commerciali/Elettronica_e_Meccanica/`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/))

| Codice BOM | File `.sc` | Componente |
| :--- | :--- | :--- |
| `MRC-COM-001` | [`COM_01_Motore_JGB37_520_Kit.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_01_Motore_JGB37_520_Kit.sc) | Motoriduttore JGB37-520 + Staffa L + Ruota (`2×`) |
| `MRC-COM-002` | [`COM_02_Ruota_Folle_AVO_EN220_D40.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_02_Ruota_Folle_AVO_EN220_D40.sc) | Ruota Folle Piroettante A.V.O. `EN220 D.040` |
| `MRC-COM-003` | [`COM_03_Waveshare_General_Driver.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_03_Waveshare_General_Driver.sc) | Scheda Waveshare General Driver for Robots (ESP32) |
| `MRC-COM-004` | [`COM_04_Mini_Cassa_Audio.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_04_Mini_Cassa_Audio.sc) | Mini Cassa Audio USB 5W |
| `MRC-COM-005` | [`COM_05_StepDown_Converter.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_05_StepDown_Converter.sc) | Convertitore DC-DC Step-Down XL4016 (`2×`) |
| `MRC-COM-006` | [`COM_06_BMS_3S_18650.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_06_BMS_3S_18650.sc) | Pacco Batterie 3S 18650 con BMS (`3×`) |
| `MRC-COM-007` | [`COM_07_Hub_USB3_Yahboom.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_07_Hub_USB3_Yahboom.sc) | Hub USB 3.0 Industriale Yahboom (`2×`) |
| `MRC-COM-008` | [`COM_08_Raspberry_Pi5_Hailo10H.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_08_Raspberry_Pi5_Hailo10H.sc) | Raspberry Pi 5 (4 GB) + AI HAT+ Hailo-10H NPU |
| `MRC-COM-009` | [`COM_09_ReSpeaker_Lite_2Mic.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_09_ReSpeaker_Lite_2Mic.sc) | Seeed Studio ReSpeaker Lite 2-Mic Array (XMOS) |
| `MRC-COM-010` | [`COM_10_OAK_D_Lite.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_10_OAK_D_Lite.sc) | Camera Stereo Depth Luxonis OAK-D Lite (FF) |
| `MRC-COM-011` | [`COM_11_SLAMTEC_RPLIDAR_C1.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_11_SLAMTEC_RPLIDAR_C1.sc) | Laser Scanner SLAMTEC RPLIDAR C1 360° |
| `MRC-COM-012` | [`COM_12_Servo_SG90.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_12_Servo_SG90.sc) | Micro Servo SG90 9g (`2×`: Antenna SX + Tilt Camera) |
| `MRC-COM-013` | [`COM_13_HC_SR04P.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_13_HC_SR04P.sc) | Sensore Ultrasuoni HC-SR04P 3.3–5V (`2×`: Front + Rear) |
| `MRC-COM-014` | [`COM_14_SSD_Esterno_USBC.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_14_SSD_Esterno_USBC.sc) | SSD NVMe Esterno USB-C |

### 4.3 Viteria, Inserti Filettati & Distanziali (`19` file in [`02_Parti_Commerciali/Viteria_e_Inserti/`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Viteria_e_Inserti/))
- **Inserti Filettati a Caldo in Ottone (`4` file, `114` occorrenze totali nel robot):** `INS_Ottone_M2x4_OD3p2.sc` (`MRC-INS-M2x4`), `INS_Ottone_M2p5x5p7_OD4p0.sc` (`MRC-INS-M2p5x5p7`), `INS_Ottone_M3x5p7_OD4p6.sc` (`MRC-INS-M3x5p7`), `INS_Ottone_M4x8p1_OD6p3.sc` (`MRC-INS-M4x8p1`).
- **Distanziali (`1` file, `8` occorrenze):** `DIST_Esagonale_M3x25_FF.sc` (`MRC-DIST-M3x25`).
- **Viti (`14` file, `136` occorrenze totali):** `VITE_DIN912_M2x6.sc`, `VITE_DIN912_M2x8.sc`, `VITE_DIN912_M2p5x6.sc`, `VITE_DIN912_M2p5x10.sc`, `VITE_DIN912_M2p5x12.sc`, `VITE_DIN912_M3x6.sc`, `VITE_DIN912_M3x8.sc`, `VITE_DIN912_M3x10.sc`, `VITE_DIN912_M3x14.sc`, `VITE_DIN912_M4x8.sc`, `VITE_ISO7380_M2p5x6.sc`, `VITE_ISO7380_M2p5x8.sc`, `VITE_ISO7380_M3x8.sc`, `VITE_ISO7380_M4x10.sc`.

---

## 5. Sistema di Coordinate e Quote Chiave (`mm`)

* **Origine Assieme (`[0, 0, 0]`):** Centro della base sul piano pavimento `Z = 0.0 mm`; fronte robot verso **`-Y`**, retro verso **`+Y`**, destra verso **`+X`**, alto verso **`+Z`**.
* **Base & Motopropulsione:** Base `PRT_01` piana a `Z = 0.0..38.5 mm` (`244 × 244 mm`, smussi `26 mm`); assale motori JGB37 a `[±75.0, -55.0, 33.5]`; ruota folle A.V.O. `D.040` a `[0.0, +78.0, 54.0]` (passo longitudinale `133.0 mm`).
* **Piani Interni:** `Piano_1` (Step-Down), `Piano_2` (Hub USB3 `Z=124/147`), `Piano_3` (`Z=177` per RPi5/Hailo + SSD), torre `3× BMS` (`Z = 78.0 / 112.6 / 147.2 mm`).
* **Sensori Frontali & Sommità:** `ReSpeaker` a `[0, -87.5, 131]` (`+12°`); `OAK-D Lite` baricentro gimbal `[0, -81.0, 197.5]` (tilt `-25°..+35°`); `HC-SR04P` frontale `[0, -90.5, 168.5]` (`-38°`) e posteriore `[0, +87.5, 186.0]` (`-42°`); base `RPLIDAR C1` a `Z = 254.0 mm` (piano laser `Z = 272.5..286.0 mm`).
