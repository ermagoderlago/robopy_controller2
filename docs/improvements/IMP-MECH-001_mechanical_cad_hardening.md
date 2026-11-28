# IMP-MECH-001: Hardening Meccanico, Verifica Tolleranze Pre-Stampa & Allineamento Cinematico CAD V2 ↔ Software

- **Failure Modes Coperti:** `FM-MECH-004`, `FM-MECH-006`, `FM-MECH-007`, `FM-MECH-013`, `FM-MECH-014`
- **Scheda Tecnica di Riferimento:** [`docs/specs/SPEC-08_mechanical_cad_and_hardware.md`](../specs/SPEC-08_mechanical_cad_and_hardware.md) (e [`SPEC-01`](../specs/SPEC-01_actuation_and_motion.md))
- **Stato:** `OPEN` (Checklist operativa da chiudere prima della stampa dei piani superiori e del collaudo elettrico/Nav2 su telaio V2)

---

## Azioni Operative Pianificate

1. **`FM-MECH-004` — Verifica Diametro Inserti a Caldo M2.5 (`OD 4.0 mm` vs `3.5 mm`)**
   - Controllare il lotto fisico acquistato prima di stampare `PRT_10_Piano_2_Batteria_Hub.sc`, `PRT_12_Piano_3_Batteria_Compute.sc`, `PRT_21_Strato3_Culla_TPU_ReSpeaker.sc`, `PRT_22_Strato3_Baffle_Frontale_TPU.sc`.
   - Se si usa il kit `HAOYULUO` (`OD 3.5 mm`), ridurre i 10 fori pilota M2.5 da `Ø 3.5 mm` a **`Ø 3.1 mm`** nei relativi file `.sc` (Zona Gialla `SPEC-08`) e rigenerare gli STL.

2. **`FM-MECH-006` — Audit Termico Strutturale Step-Down / RPi5 su PLA (`Tg ~60 °C`)**
   - Al primo burn-in del telaio V2, misurare la temperatura superficiale di `PRT_09_Piano_1_Potenza` sotto i due XL4016 e di `PRT_12_Piano_3_Batteria_Compute` sotto RPi5 + Hailo-10H.
   - Se la superficie plastica supera `50 °C` sotto carico prolungato, ristampare `PRT_09` e `PRT_12` in **PETG / ASA** (o aggiungere distanziali isolanti).

3. **`FM-MECH-007` — Protezione Meccanica Gimbal SG90 Tilt OAK-D (`-25°..+35°`)**
   - Impiegare esclusivamente un cavo **USB-C 3.0 morbido / angolato con ampio gioco** lungo la culla basculante per evitare coppie parassite sugli ingranaggi in plastica dell'SG90.
   - Impostare e testare i finecorsa PWM nel nodo servo (`-25°..+35°`) con rampa lenta prima dell'assemblaggio definitivo dell'elmo.

4. **`FM-MECH-013` — Sincronizzazione Parametri Geometrici CAD V2 ↔ Software (`SPEC-01` & Nav2)**
   - A montaggio fisico completato, misurare raggio effettivo sotto carico delle ruote `Ø 67 mm` e carreggiata reale centro-pneumatici (`X = ±75` motore / pneumatici `±105 mm` entro `244 × 244 mm`).
   - Previa approvazione umana (Zona Gialla `SPEC-01` / `SPEC-08`), aggiornare `wheel_radius`, `wheel_separation`, `urdf/` e i poligoni di `nav2_collision_monitor` / costmap footprint.

5. **`FM-MECH-014` — Verifica Calibro Connettore Magnetico `C-C1-09 6P`**
   - Misurare il connettore reale prima di stampare le cartucce `Inserto_Pogo_Robot` e `Inserto_Pogo_Base` della stazione di ricarica; se diverso da `26.0 × 6.5 × 5.5 mm`, aggiornare i soli file cartuccia.
