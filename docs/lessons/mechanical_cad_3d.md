# Lezioni Apprese: Progettazione CAD 3D Modulare, SolidCraft & Stampa Centauri Carbon

Questo file raccoglie le evidenze tecniche reali emerse durante l'evoluzione meccanica di **Marcus V2** (da file monolitico V4.4 a progetto modulare a 63 parti univoche e slicing su **Elegoo Centauri Carbon + Canvas**).

---

## 1. Piatto Elegoo Centauri Carbon (`256×256`) & Zona di Esclusione (`246×0..256×20`)
* **Problema rilevato:** La prima base da `250 × 250 mm` con `auto_brim` da `5 mm` generava in **Elegoo Slicer 1.5.3.5** l'errore bloccante *"troppo vicino all'area di esclusione, potrebbero verificarsi collisioni durante la stampa"* sull'angolo anteriore destro `[246..256] × [0..20] mm` (area taglierina/spurgo Canvas).
* **Soluzione validata (`FM-MECH-001`):**
  1. Ridurre l'ingombro massimo stampabile a **`244.0 × 244.0 mm`** con **smussi a 45° da `26.0 mm`** ai quattro angoli.
  2. Centrare il pezzo esattamente a `(128.0, 128.0, 0.0)` sul piatto (`X,Y = [6.0, 250.0] mm`), ottenendo **`6.0415 mm`** di distanza minima reale dalla zona `[246..256] × [0..20]`.
  3. Impostare `brim_type: "no_brim"` e compensare il distacco angoli con `textured_plate_temp = 60 °C`, ventola ausiliaria `0%` (`additional_cooling_fan_speed = 0`) e primo strato a `45 mm/s` (`FM-MECH-012`).
* **Verifica CLI Elegoo Slicer 1.5.3.5:** `--slice 0 --export-3mf` completato con exit code `0`, `192` layer, `212.72 g` (`70.19 m`), `23 779 s` (~`6 h 36 min`), `support_used=false`. In `Metadata/slice_info.config` compare solo un warning non bloccante `bed_temperature_too_high_than_filament` (`level="3"`, `error_code="1000C001"`) dovuto ai `60 °C` su Textured PEI (abbassabile a `55 °C` se si desidera zero warning, tenendo monitorata l'adesione degli spigoli).

---

## 2. Integrità B-Rep SolidCraft (`open_bodies_skipped == 0`) & Pulizia Visiera
* **Problema rilevato:** Modelli STEP importati (`OAK-D-LITE-FF.stp`, `C1M1_appearance_V2_20230926.3d_model.stp`) presentavano superfici aperte (`open bodies`) e schizzi di costruzione lasciati visibili davanti alla visiera della `OAK-D Lite`.
* **Soluzione validata (`FM-MECH-002`):** Conversione e verifica B-Rep chiusa su tutte le 14 parti commerciali e 30 parti stampabili (`solidcraft-cli` `inspect.interference` / `eval` ➔ `open_bodies_skipped = 0`), con comando esplicito di occultamento schizzi e geometrie di costruzione in ogni `.sc`.

---

## 3. Stabilità Longitudinale in Retromarcia & Ruota Folle A.V.O. `EN220 D.040`
* **Problema rilevato:** La sfera folle metallica originale era rumorosa su pavimento domestico e troppo vicina all'asse delle ruote motrici, introducendo rischio di beccheggio/ribaltamento posteriore in frenata o retromarcia.
* **Soluzione validata (`FM-MECH-003`):**
  1. Sostituzione con ruota girevole industriale in gomma **A.V.O. S.p.A. `Cat.EN220 D.040`** (`Ø 40 × 15 mm`, `H_tot = 54.0 mm`, piastra `40 × 40 mm`, portata `15 daN`, `4× M4×8`).
  2. Riposizionamento a `CASTER_Y = +78.0 mm` rispetto all'asse motori `MOTOR_Y = -55.0 mm` (passo **`133.0 mm`**), con pozzetto passante `Ø 82.0 mm` nella Base piana a `Z = 0.0 mm` per rotazione libera a 360° e luce di `+5.25 mm` rispetto al driver Waveshare.

---

## 4. SolidCraft CLI: Gerarchia Flattened Occurrences, Limite Triangoli `Compact` e Tavola `TAV_06`
* **Scoperte operative critiche:**
  1. `component.insert_design` di un sotto-assieme (`SUB_01..05`) in `Assieme_Generale_Marcus.sc` **appiattisce** i corpi sul componente top-level (`path: [sub_occ]` di lunghezza 1, non `[sub_occ, child_occ]`).
  2. Il profilo CPU `Compact` del renderer `shaded` ha un limite di **`262 144` triangoli**: `SUB_05` (`262 840` triangoli) richiede `visual_style: "visible"` per le viste ortografiche 2D, mentre `SUB_04` (che contiene lo STEP complesso di `OAK-D Lite`) fallisce in modalità vettoriale `"visible"` a scala `1:2` (`collapsed curve`) ma funziona regolarmente in `"shaded"`.
  3. Eseguire comandi 2D (`drawing.balloon.add`, `drawing.check`, `drawing.export`) sull'intero `Assieme_Generale_Marcus.sc` da `321` occorrenze causa esplosione $O(N^2)$ della proiezione HLR (`> 220 s` CPU, `1.3–3.0 GB` RAM, timeout). **Soluzione adottata:** lasciare `Assieme_Generale_Marcus.sc` pulito come master 3D puro e generare la tavola generale `TAV_06` nello schema dedicato leggero `TAV_06_Assieme_Generale_Schema.sc` (5 livelli strutturali rappresentativi + BOM `MRC-SUB-01..05` + immagine render completa 3D da 321 parti, completato in `~27 s` con `drawing.check findings=0`).
  4. Impostare sempre `SOLIDCRAFT_GPU=cpu` nelle esecuzioni CLI headless e lanciare un solo processo `solidcraft-cli.exe` per volta su host con ~7 GB RAM.

---

## 5. Attenzioni Aperte Pre-Stampa & Pre-Montaggio
1. **Inserti M2.5 (`FM-MECH-004`):** I 10 fori CAD M2.5 sono progettati a **`Ø 3.5 mm`** per `Ruthex RX-M2.5×5.7` (`OD 4.0 mm`). Se si usa il kit `HAOYULUO` (`OD 3.5 mm`), occorre stringere i fori a **`Ø 3.1 mm`** prima di stampare `PRT_10`, `PRT_12`, `PRT_21`, `PRT_22`.
2. **Delta Cinematico CAD V2 vs `SPEC-01` (`FM-MECH-013`):** Nel CAD V2 le ruote motrici del kit JGB37-520 misurano `Ø 67 × 26 mm` (centro ruote `X = ±75 mm` per i motori + carreggiata esterna pneumatici `±118 mm`), mentre `SPEC-01` riporta ancora i valori nominali storici `Ø 65 mm` / `W = 145 mm` (o `0.091 / 0.29 m` in ECO precedenti). A montaggio fisico avvenuto, allineare `waveshare_motor_driver.py` e i poligoni `nav2_collision_monitor` al telaio V2 `244 × 244 mm`.
3. **Temperatura PLA vs PETG (`FM-MECH-006`):** La Base può essere stampata in PLA Nero per prototipazione rapida (`README_Stampa_Base_ElegooSlicer_1535.md`), ma i supporti adiacenti a Step-Down XL4016 (`PRT_09`) e Raspberry Pi 5 / Hailo-10H (`PRT_12`) vanno monitorati termicamente e migrati a PETG se le temperature locali si avvicinano a `55–60 °C`.
