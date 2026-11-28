# MARCUS — Distinta Acquisti (Amazon & AliExpress) e Specifiche Costruttive 3D

> **Documento Master** del progetto meccanico ed elettronico di **Marcus** (Robot V4.4: Base 100% Piana `244 × 244 mm` smussi `26 mm` Centauri Carbon + Corpi 100% Solidi Chiusi + Schizzi Nascosti + Tavole 2D/BOM + Ruota A.V.O. `D.040` + Gimbal Tilt OAK-D su 2° SG90 + Stazione di Ricarica + Pipeline Blender Mandalorian).
> Aggiornato al: **2026-11-25** · Stampante di riferimento: **Elegoo Centauri Carbon (`256 × 256 × 256 mm`, zona esclusione `246×0..256×20`) + modulo Canvas Multicolore**.

---

## 1. Acquisti Amazon.it (Viteria, Inserti Filettati, Distanziali — Prime `0 €`)

| Categoria | Prodotto | Q.tà conf. | Fabbisogno Totale | Prezzo Rif. | Spedizione | Link Amazon.it | Stato | Note Tecniche CAD |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: | :--- |
| **Inserti M3** | **ruthex RX-M3×5,7** (`OD 4.6 mm × 5.7 mm`) | 100 pz | **96 pz** (86 robot + 10 dock) | 8,49 € | Prime 0 € | [Amazon B08BCRZZS3](https://www.amazon.it/dp/B08BCRZZS3) | `[ ]` | Match **100%** sui fori CAD `Ø 4.0 mm` (1 conf. da 100 copre tutto!). |
| **Inserti Kit M2–M6** | **HAOYULUO 300 pz** (`M2×4 OD 3.2`, `M2.5×5 OD 3.5`, `M3`, `M4×8 OD 6.0`) | 300 pz | `14× M2`, `10× M2.5`, `4× M4` | 9,99 € | Prime 0 € | [Amazon B0D6YJ86YP](https://www.amazon.it/dp/B0D6YJ86YP) | `[ ]` | **ATTENZIONE M2.5:** questi hanno `OD 3.5 mm` ➔ stringere i 10 fori CAD M2.5 da `3.5` a **`3.1 mm`** prima di stampare (oppure usare Ruthex `RX-M2.5×5,7` `OD 4.0 mm`). |
| **Viti M3** | **HAOCHEN 1109 pz Viti & Dadi M3 DIN 912** (nero 12.9, 4–30 mm) | 1109 pz | **108 pz** + 4 dadi | 13,88 € | Prime 0 € | [Amazon B0CY1ZR8XS](https://www.amazon.it/dp/B0CY1ZR8XS) | `[ ]` | Include `55× M3×6/8/10`, `30× M3×14/16`, `330` dadi (copre tutto con margine!). |
| **Viti M2.5** | **HAOCHEN 840 pz Viti & Dadi M2.5 DIN 912** (nero 12.9, 4–25 mm) | 840 pz | **22 pz** | 10,99 € | Prime 0 € | [Amazon B0CY1YZZC8](https://www.amazon.it/dp/B0CY1YZZC8) | `[ ]` | Include `40× M2.5×6/8/10/12` (RPLIDAR C1 usa `M2.5×8`, presa `3.8 mm ≤ 4.0 mm`). |
| **Viti M2** | **wugongshan 660 pz Viti & Dadi M2 DIN 912** (nero, 4–16 mm) | 660 pz | **16 pz** | 7,98 € | Prime 0 € | [Amazon B0CPHM3RC1](https://www.amazon.it/dp/B0CPHM3RC1) | `[ ]` | Include `40× M2×6/8` (`HC-SR04P`, `2× SG90`, antenna, gimbal camera 4-barre, ReSpeaker). |
| **Viti M4** | **RUGLAMZHIP 300 pz Viti & Dadi M4 DIN 912** (nero, 8–35 mm) | 300 pz | **6 pz** | 7,99 € | Prime 0 € | [Amazon B0DSW5CY1X](https://www.amazon.it/dp/B0DSW5CY1X) | `[ ]` | Include `15× M4×8` (`4×` ruota folle A.V.O.) e `15× M4×10` (`2×` OAK-D VESA-75). |
| **Distanziali Batterie** | **YOKIVE 20 pz Distanziali Esagonali Ottone M3×25 mm F-F** *(opzionale)* | 20 pz | **8 pz** | 11,19 € | Prime 0 € | [Amazon B0BWXL55Y3](https://www.amazon.it/dp/B0BWXL55Y3) | `[ ]` | Uniscono i 3 pacchi BMS 18650 in una torre monolitica rigida. |
| **Consumabili Dock** | **Piedini silicone antiscivolo `Ø 20–22 mm`** + **Presa DC pannello `5.5×2.1 mm` (foro `Ø 8.2 mm`)** + **Malta cementizia** | — | `4` piedini, `1` presa, `~2.5 kg` malta | — | — | *(da aggiungere)* | `[ ]` | Per zavorra e grip a pavimento della base di ricarica. |

> **Totale indicativo Amazon.it Prime:** **`59,32 €`** (solo inserti + viti) · **`70,51 €`** (inclusi i 20 distanziali M3×25 mm).

---

## 2. Acquisti AliExpress & Componenti Elettronici / Meccanici di Bordo

| Componente | Modello / Codice | Q.tà | Link Acquisto (AliExpress / Store) | Stato | Modello 3D Locale |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **BMS + Portabatterie 18650 (3S)** | Shield 3× 18650 con BMS integrato | 3 | [AliExpress 4000648416374](https://it.aliexpress.com/item/4000648416374.html) | `[x]` Acquistato | [bms_3s_18650.sc](file:///D:/LUCA/marcus/3D/Solidcraft/bms_3s_18650.sc) |
| **Connettore Magnetico Ricarica** | **C-C1-09 6P** (set maschio + femmina, 6 pin + 2 magneti) | 1 set | AliExpress — *BeiXinYou Trading Co.* (`C-C1-09 6P`, ~2,07 €) *(aggiungere URL ordine)* | `[x]` Acquistato | [pogo_c_c1_09_6p_male.sc](file:///D:/LUCA/marcus/3D/Solidcraft/pogo_c_c1_09_6p_male.sc) / [female](file:///D:/LUCA/marcus/3D/Solidcraft/pogo_c_c1_09_6p_female.sc) |
| **Motori + Ruote + Staffe L** | **JGB37-520** 12V con encoder + ruota `Ø 67 × 26 mm` + staffa L | 2 | *(inserire link AliExpress — Songpuwei)* | `[x]` Posseduto | [motore_jgb37_520_kit.sc](file:///D:/LUCA/marcus/3D/Solidcraft/motore_jgb37_520_kit.sc) |
| **Ruota Folle Posteriore** | **A.V.O. S.p.A. `Cat. EN220 D.040`** girevole in gomma nera (`Ø 40 × 15 mm`, piastra `40 × 40`, `H = 54 mm`, portata `15 daN`, EAN `8018793136990`) | 1 | [A.V.O. S.p.A. Serie EN220](https://www.avo.it/) *(Made in Italy — Gravellona Toce)* | `[x]` Posseduto | [ruota_folle_avo_en220_d40.sc](file:///D:/LUCA/marcus/3D/Solidcraft/ruota_folle_avo_en220_d40.sc) |
| **Driver Motori + ESP32** | **Waveshare General Driver for Robots** (Rev 1.2) | 1 | *(inserire link)* | `[x]` Posseduto | [waveshare_general_driver.sc](file:///D:/LUCA/marcus/3D/Solidcraft/waveshare_general_driver.sc) |
| **Convertitori Step-Down** | Buck DC-DC 300W / XL4016 con doppio dissipatore (`65 × 48 mm`) | 2 | *(inserire link)* | `[x]` Posseduto | [step_down_converter.sc](file:///D:/LUCA/marcus/3D/Solidcraft/step_down_converter.sc) |
| **Single Board Computer + NPU** | **Raspberry Pi 5 (4 GB)** + **AI HAT+ 2 (Hailo-10H)** | 1 | *(inserire link)* | `[x]` Posseduto | [raspberry_pi5_hailo10h.sc](file:///D:/LUCA/marcus/3D/Solidcraft/raspberry_pi5_hailo10h.sc) |
| **Hub USB 3.0** | **Yahboom USB 3.0 Hub** (impilati) | 2 | *(inserire link)* | `[x]` Posseduto | [hub_usb3_yahboom.sc](file:///D:/LUCA/marcus/3D/Solidcraft/hub_usb3_yahboom.sc) |
| **SSD Esterno NVMe** | Box SSD NVMe USB-C volante (`~100 × 36 × 12 mm`) | 1 | *(inserire link)* | `[x]` Posseduto | Rif. `SSD_Esterno_USBC_Ref` |
| **Camera Stereo Depth** | **Luxonis OAK-D Lite (FF)** | 1 | *(inserire link)* | `[x]` Posseduto | [OAK-D-LITE-FF.stp](file:///D:/LUCA/marcus/3D/OAK-D-LITE-FF.stp) |
| **LiDAR 360°** | **SLAMTEC RPLIDAR C1M1** | 1 | *(inserire link)* | `[x]` Posseduto | [rplidar_c1_real.sc](file:///D:/LUCA/marcus/3D/Solidcraft/rplidar_c1_real.sc) |
| **Array Microfoni + LED RGB** | **Seeed Studio ReSpeaker Lite 2-Mic** (XMOS + XIAO ESP32S3) | 1 | *(inserire link)* | `[x]` Posseduto | [respeaker_lite_2mic.sc](file:///D:/LUCA/marcus/3D/Solidcraft/respeaker_lite_2mic.sc) |
| **Altoparlante** | Mini cassa audio `50 × 45 × 22 mm` con alette laterali | 1 | *(inserire link)* | `[x]` Posseduto | [mini_cassa_audio.sc](file:///D:/LUCA/marcus/3D/Solidcraft/mini_cassa_audio.sc) |
| **Sensori Ultrasuoni** | **HC-SR04P** (3.3–5.5V, `45 × 20 mm`) | 2 *(su 1 front + 1 rear)* | *(inserire link AliExpress)* | `[x]` Posseduto | [hc_sr04p.sc](file:///D:/LUCA/marcus/3D/Solidcraft/hc_sr04p.sc) |
| **Micro Servo SG90 (×2)** | **SG90 9g** 180° (kit da 6 pz, ingranaggi in plastica) | 2 *(usati: Antenna + Tilt Camera)* | *(inserire link AliExpress)* | `[x]` Posseduto | [servo_sg90.sc](file:///D:/LUCA/marcus/3D/Solidcraft/servo_sg90.sc) |

---

## 3. Distinta Esatta Viteria, Inserti & Tolleranze Fori CAD

### 3.1 Standard Fori Inserti Filettati a Caldo (Stile Ruthex)

| Filetto | Inserto Rif. | OD Inserto | Altezza Inserto | Foro Pilota CAD | Foro Passante Vite | Note |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **M2** | `M2×4.0` | `3.2 mm` | `4.0 mm` | **`Ø 2.8 mm`** | `Ø 2.2 mm` | `HC-SR04P`, `SG90`, `ReSpeaker` |
| **M2.5** | Ruthex `RX-M2.5×5.7` | `4.0 mm` *(3.5 su HAOYULUO!)* | `5.7 mm` | **`Ø 3.5 mm`** *(`3.1 mm` se OD 3.5)* | `Ø 2.8 mm` | `RPi5/Hailo`, baffle acustico, `RPLIDAR C1` |
| **M3** | Ruthex `RX-M3×5.7` | `4.6 mm` | `5.7 mm` | **`Ø 4.0 mm`** | `Ø 3.4 mm` | Telaio, colonne, corazza, elmo, stazione di ricarica |
| **M4** | Ruthex `RX-M4×8.1` | `6.3 mm` *(6.0 su HAOYULUO)* | `8.1 mm` | **`Ø 5.6 mm`** | `Ø 4.5 mm` | Ruota folle (`M4×8`) e `OAK-D Lite` VESA-75 (`M4×10`) |

### 3.2 Conteggio Esatto Pezzi (Marcus V4 + Stazione di Ricarica + Stampo Cemento)

| Tipo | Marcus V4 | Stazione Ricarica + Stampo | **TOTALE** | Impiego Principale |
| :--- | :---: | :---: | :---: | :--- |
| **Inserti M2×4** | 14 | 0 | **14** | 4× pod `HC-SR04P`, 2× servo antenna, 2× servo camera, 4× gimbal 4-barre, 2× `ReSpeaker` |
| **Inserti M2.5×5.7** | 10 | 0 | **10** | 8× Hub USB3, 2× baffle acustico TPU |
| **Inserti M3×5.7** | 86 *(incl. 2× paraurti dock + 8× supporto ruota A.V.O.)* | 10 | **96** | Base, colonne, supporto ruota, piani, corazza, elmo, LiDAR plate, dock & cartucce |
| **Inserti M4×8.1** | 4 | 0 | **4** | Piastra `Supporto_Ruota_Folle_AVO` (4 fori `27 × 27 mm` per A.V.O. `D.040`) |
| **Viti M2×6** | 15 | 0 | **15** | 4× `HC-SR04P`, 2× `ReSpeaker`, 2× `SG90` antenna, **7× gimbal camera** (2× servo + 2× perni + 1× mozzo + 2× biella) |
| **Viti M2×8** | 1 | 0 | **1** | Perno assiale millerighe `Antenna_Espressiva_SX` su `SG90` |
| **Viti M2.5×6** | 10 | 0 | **10** | 4× Hailo top, 4× Hub, 2× baffle acustico |
| **Viti M2.5×8** | 4 | 0 | **4** | **SLAMTEC RPLIDAR C1** *(presa max `3.8 mm ≤ 4.0 mm` datasheet!)* |
| **Viti M2.5×10** | 4 | 0 | **4** | Stack Hub USB 3.0 |
| **Viti M2.5×12** | 4 | 0 | **4** | Fissaggio inferiore Raspberry Pi 5 |
| **Viti M3×6** | 16 | 0 | **16** | Torre batterie (su distanziali `M3×25`), Waveshare driver |
| **Viti M3×8** | 36 | 6 | **42** | Motori JGB37, corazza base, `Colonna_Caster` base, staffe, pedana dock, freccia |
| **Viti M3×10** | 34 | 6 | **40** | Colonne strutturali, supporto ruota A.V.O. (`2×` colonne + `4×` Piano 1), base elmo (`Ø 11 mm`), torre QR |
| **Viti M3×14** | 6 | 0 | **6** | Giunzione semicalotte elmo anteriore ↔ posteriore |
| **Viti M3×16 + Dadi M3** | 0 | 4 (+4 dadi) | **4 (+4 dadi)** | Chiusura 2 semi-gusci `Stampo_Cemento_SX/DX` |
| **Viti M4×8** | 4 | 0 | **4** | Fissaggio piastra ruota folle **A.V.O. `Cat.EN220 D.040`** (`4× M4×8`) |
| **Viti M4×10** | 2 | 0 | **2** | `OAK-D Lite` VESA-75 posteriore |
| **Distanziali M3×25 F-F** | 8 | 0 | **8** | Torre monolitica 3× pacchi BMS 18650 |

---

## 4. Specifiche Dimensionali Hardware per la Modellazione 3D (Bibbia CAD)

Tutte le misure seguenti sono state verificate da calibro/schizzi quotati o datasheet ufficiali e sono utilizzate nei modelli `.sc`:

| Componente | Ingombro Esterno (`L × P × H`) | Schema Fori & Interassi | Dettagli Critici per CAD / Passacavi |
| :--- | :--- | :--- | :--- |
| **Waveshare General Driver** | PCB `56 × 65 × 1.6 mm` · `H_tot = 27 mm` | `4× Ø 3.0 mm` a `49 × 58 mm` | Simmetria centrale (`[0.0, -1.0, 24.5]`, `180°`) con scarico torrette `WS_UnderModule_Relief`; `+1.5 mm` dalle staffe motori e **`+5.25 mm`** dall'inviluppo 360° della ruota A.V.O. |
| **BMS 3S 18650 (×3)** | PCB `83.2 × 78.8 × 1.6 mm` (`88.2 mm` con porte) · `H = 28 mm` | `4× Ø 3.0 mm` a `74.0 × 71.3 mm` | Piedini inferiori `8 mm`, componenti retro max `4 mm`. Quote `Z` torre: `78.0 / 112.6 / 147.2 mm` (top `176.8 mm`). |
| **Step-Down DC-DC (×2)** | PCB `65 × 36.5 × 1.2 mm` · totale `65 × 48 × 25 mm` | `4× Ø 3.0 mm` agli angoli | Dissipatori sporgono lateralmente fino a `48 mm`, pin sotto max `3 mm`. |
| **Motori JGB37-520 + Ruote** | Motore `Ø 37/33 × L 50 mm` · Ruota `Ø 67 × 26 mm` | Staffa L `4× M3` a `24 × 26 mm` | Asse ruote a **`[±75.0, -55.0, 33.5] mm`**, carreggiata esterna pneumatici `X = ±118.0 mm` entro la scocca `244 × 244 mm`. |
| **Ruota Folle A.V.O. `EN220 D.040`** | Piastra `40 × 40 × 1.5 mm` · Ruota gomma `Ø 40 × 15 mm` · `H_tot = 54.0 mm` · trail `20 mm` (`R_360 = 40 mm`) | `4× Ø 5.0 mm` a **`27.0 × 27.0 mm`** (`22 mm` luce interna) | Posizionata a **`[0, +78.0, 54.0]`** entro piastra `244 × 244 mm` (parete posteriore chiusa `3.0 mm` su `Y = +119..+122`). Contatto a terra `Z = 0.0`, pozzetto `Ø 82.0 mm` nella base 100% piana. |
| **Mini Cassa Audio** | Box `50 × 45 × 22 mm` + 2 alette (`t = 4 mm`) | `2× Ø 3.2 mm` a `X = ±28.5 mm` | Posizionata a `Y_retro = -77.5 mm` (`Y = -99.5..-77.5, Z = 36.5 mm`, `+2.5 mm` davanti alle staffe motori JGB37). |
| **Raspberry Pi 5 + Hailo-10H** | RPi5 `85 × 56 × 1.6 mm` · HAT `65 × 56.5 mm` (`+16 mm` standoff) | `4× M2.5` a `58 × 49 mm` | Spostato a sinistra (`X = -12 mm`) su Piano 3 (`Z = 177 mm`) per aprire il passacavi USB 3.0 destro (`24 × 48 mm`) e la baia del 2° servo SG90 camera. |
| **Hub USB 3.0 Yahboom (×2)** | `~85 × 45 mm` impilati | `4× M2.5` | Posizionati a `Y = -38 mm`, `Z = 124 mm` e `Z = 147 mm` con `4× Distanziale_Hub_Stack`. |
| **OAK-D Lite (FF) + Gimbal Tilt** | STEP reale `91 × 28 × 17.5 mm` ([oak_d_lite_solid.sc](file:///D:/LUCA/marcus/3D/Solidcraft/oak_d_lite_solid.sc), `0` corpi aperti) · culla bilanciata `Culla_Tilt_OAKD_SG90` | VESA-75 `2× M4` (`±37.5 mm`) | **Motorizzata in tilt `-25°` (ostacoli a terra) ↔ `+35°` (persone in piedi), escursione `60°`!** Fulcro sul baricentro `[0, -81.0, 197.5]`, comandata dal 2° SG90 via quadrilatero 1:1 (`Leva_Culla_Camera` + `Biella_Tilt_OAKD` + `Squadretta_Servo_Camera`). Visiera aperta `Z = 179..217 mm`, schizzi/costruzioni nascosti. |
| **ReSpeaker Lite 2-Mic** | PCB `82 × 34.2 × 1.7 mm` | `2× Ø 2.2 mm` asimmetrici (`inset 2.6`, `x2 = 60.2`) | Centro `[0, -87.5, 131]`, inclinata **`+12°`**, in **guscio acustico 3 strati** (`PETG 2 mm + schiuma 3 mm + TPU 1.5 mm`) con doppia uscita USB-C (ESP32 SX + XMOS/Casse DX). LED RGB centrale WS2812 a `X_loc = +1.5, Y_loc = 0`. |
| **SLAMTEC RPLIDAR C1M1** | STEP reale (`55.6 × 55.6 × 41.3 mm`) | `4× M2.5` a `43 × 43 mm` | Base a `Z = 254.0 mm` su piattaforma **aperta senza copertura**; piano laser `Z = 272.5..286.0 mm` (su dock `Z = 276..289.5 mm`). |
| **HC-SR04P (×2)** | PCB `45 × 20 × 1.6 mm` · 2 trasduttori `Ø 16 × 12 mm` (interasse `26 mm`) | Bloccati sui bordi da `2× M2×6` (`X_loc = ±24`) | **1× Anteriore** `[0, -90.5, 168.5]` a `38°` giù (pavimento a `18.1 cm`); **1× Posteriore** `[0, +87.5, 186.0]` a `42°` giù (pavimento a `16.9 cm`). |
| **Micro Servo SG90 9g (×2)** | Corpo `22.5 × 12.2 × 22.7 mm` · alette `32.2 mm` | `2× Ø 2.2 mm` a `27.4 mm` | **#1 Antenna SX:** mozzo orecchio `[-90, +36, 184]` (punta max `Z = 244 mm`). **#2 Tilt Camera:** baia destra `[+48, -53.5, 200.5]` sopra le porte RPi5, comanda il gimbal OAK-D (`-25°..+35°`) con quadrilatero 1:1. |
| **Pogo Magnetico `C-C1-09 6P`** | `26.0 × 6.5 × 5.5 mm` *(da verificare col calibro all'arrivo!)* | 6 pin passo `2.54 mm` + 2 magneti `Ø 4.0 mm` | Montato in **2 cartucce minuscole sostituibili** (`Inserto_Pogo_Robot` femmina + `Inserto_Pogo_Base` maschio con asole `±1.5 mm`). |

---

## 5. Specifiche di Costruzione & Stampa 3D (Elegoo Centauri Carbon + Canvas)

### 5.1 Vincoli Geometrici & Meccanici Fondamentali
1. **Volume di stampa massimo e zona di esclusione Centauri Carbon:** ogni singola parte stampabile è progettata rigorosamente entro **`244 × 244 × 200 mm`** con **smussi d'angolo a 45° da `26.0 mm`** (sul piatto `256 × 256 mm` con area di esclusione `246x0..256x20`, garantisce **`+6.04 mm`** di luce libera agli spigoli e **`> 1.0 mm`** di margine netto anche con `auto_brim` da `5 mm`).
2. **Stampa senza supporti (o minimi):**
   - `Base_Telaio_250x250` (`244 × 244 mm`, pronta centrata in [Base_Telaio_Pronta_CentauriCarbon.3mf](file:///D:/LUCA/marcus/3D/Solidcraft/Base_Telaio_Pronta_CentauriCarbon.3mf) a `(128, 128, 0)`): **100% piana senza ponti né sbalzi** (`Z = 0` sul piatto, zero supporti!), pozzetto circolare passante `Ø 82.0 mm` per rotazione 360° della ruota A.V.O. `D.040`, collare di irrigidimento `Ø 86 mm` (rifilato entro la cavità della corazza) + griglia di nervature da `6 mm` verso l'alto.
   - `Supporto_Ruota_Folle_AVO` + `Colonna_Caster_SX/DX`: piastra rettangolare completamente piana (`110 × 46 × 12 mm`, zero supporti!) con `4×` inserti M4×8.1 sotto e `4×` M3×5.7 sopra verso `Piano_1_Potenza`, sostenuta da 2 colonne `Ø 11 mm`.
   - `Corazza_Inferiore_250x250`: monoblocco con spallacci a 3 gradini integrati, logo `"MARCUS"` frontale in rilievo e posteriore chiuso.
   - `Calotta_Elmo_Anteriore/Posteriore`: 4 lamature verticali d'angolo `Ø 11.0 mm` (`±89.5, ±93.5`) per libero accesso verticale della chiave a brugola sulle viti `M3×10`.
   - **Stazione di Ricarica (9 parti):** tutte **ZERO supporti**, con pedana piana (`3.5 mm`) + rampa ultra-dolce **`1.5°`** (garantisce **`+1.55 mm`** di luce sotto la base di Marcus da `4.5 mm` in salita) divise in 4 piastrelle ad incastro a **coda di rondine** (`gioco FDM 0.25–0.30 mm`).
   - **Zavorra in cemento:** vano `192 × 83 × 68 mm`, blocco colato `189 × 80 × 65 mm` (`~2.3–3.0 kg`, gioco `1.5 mm` per lato) tramite stampo riutilizzabile in 2 semi-gusci imbullonati (`4× M3×16`).

### 5.2 Regole Speciali per Parti Ottiche, Acustiche e Multicolore (Canvas)
- **Diffusore `"M"` Retroilluminato (`Diffusore_M_RGB_06mm`, spessore `0.60 mm`):**
  - Stampare in **PLA Bianco Naturale / Traslucido**, layer **`0.20 mm`** (**3 layer pieni, infill 100%**) così diffonde in modo uniforme il LED RGB WS2812 del ReSpeaker senza bloccare la luce.
- **Guscio Acustico ReSpeaker (3 strati anti-rumore ventole):**
  - `Strato1_Guscio_Acustico_Esterno`: **PETG / PLA+** rigido (pareti `2 mm`).
  - `Strato2_Schiuma_Fonoassorbente`: ritagliare in **gommapiuma/neoprene morbido `3 mm`** (o stampare in TPU con 15% gyroid).
  - `Strato3_Culla_TPU_ReSpeaker` + `Strato3_Baffle_Frontale_TPU`: stampare in **TPU 95A** (disaccoppiamento vibrazioni + tenuta sui canali di `MIC 1` e `MIC 2`).
- **AprilTag 3D Multicolore (`tag36h11` ID `0`, `80.00 × 80.00 mm` su piastra `120 × 120 × 2.0 mm`):**
  - **OBBLIGATORIO:** **sfondo/bordo esterno BIANCO opaco** + **pattern interno NERO opaco** (mai invertire i colori: il detector AprilTag cerca contrasto scuro-interno/chiaro-esterno con quiet zone bianca `≥ 10 mm`).
  - Stampare **A FACCIA IN GIÙ su `Z = 0`** (già orientato nel `.3mf`), **PLA Matte Bianco + PLA Matte Nero** (no lucidi!), intarsio complanare `0.60 mm` (**0.00 mm di rilievo** ➔ zero ombre, solo **3 cambi filamento** sul Canvas!).
  - Parametro ROS 2 `apriltag_ros` / `opennav_docking`: `family: "36h11"`, `id: 0`, **`size: 0.080`**.

### 5.3 Palette Colori Elegoo + Canvas (e Futuro Restyling Blender)
| Colore Filamento | Materiale Consigliato | Parti Assegnate |
| :--- | :--- | :--- |
| **Nero Opaco** | PETG / PLA Matte | Telai interni (`Base`, `Piani 1–3`, `Colonne`, `Staffa`), `Piattaforma LiDAR`, stelo antenna, pedana + rampa dock, pattern `AprilTag`. |
| **Grigio Antracite** | PLA Matte / PETG | `Corazza_Inferiore`, `Calotta_Elmo` (ant/post), `Base_Zavorra_Dock`, `Torre_QR_Dock`. |
| **Arancione Vivo** | PLA+ / PETG | Spallacci a gradini (o smussi), punta antenna espressiva, anello orecchio DX, cartucce porta-pogopin, dettagli hi-tech visiera e torre dock. |
| **Bianco Opaco / Naturale** | PLA Matte *(Bianco Naturale per diffusore `"M"`)* | Scritte `MARCUS` e `MARCUS DOCK`, piastra `AprilTag`, diffusore `"M"` da `0.60 mm`. |

---

## 6. Indice File 3D Pronti (Verificati B-Rep a `0 interferenze` — Versione GitHub Online)

> **Nota Architetturale V2:** Tutti i file `.sc` granulari, i `5` sotto-assiemi, le tavole 2D ISO A3, il libretto di montaggio PDF/MD e i file di stampa `ver_2` per Centauri Carbon sono ora versionati nel repository Marcus sotto [`hardware/cad_3d_v2/`](../../hardware/cad_3d_v2/) (mappa completa per Antigravity in [`MARCUS_3D_MODELS_ARCHITECTURE.md`](MARCUS_3D_MODELS_ARCHITECTURE.md)).

| Assieme / Parte | File SolidCraft (`.sc`) | Stampa 3D / Manuale | Tavole 2D / Presets |
| :--- | :--- | :--- | :--- |
| **Marcus V2 Modulare Completo** *(`63` parti `.sc`, `5` sotto-assiemi, `321` occorrenze, `0` corpi aperti)* | [`Assieme_Generale_Marcus.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/Assieme_Generale_Marcus.sc) · [`01_Parti_Stampabili/`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/) | [`Libretto_Montaggio_Marcus_V2.pdf`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Libretto_Montaggio_Marcus_V2.pdf) · [`.md`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Libretto_Montaggio_Marcus_V2.md) | [`Tavole_2D_Montaggio_Viteria_Marcus_V2.pdf`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D_Montaggio_Viteria_Marcus_V2.pdf) · [`TAV_06_Assieme_Generale_Schema.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_06_Assieme_Generale_Schema.sc) |
| **Base Telaio `244×244` Pronta per Slicer** *(Centauri Carbon + Canvas, `gyroid 25%`, `6.04 mm` margine)* | [`PRT_01_Base_Telaio_244x244.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_01_Base_Telaio_244x244.sc) · [`SUB_01`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/SUB_01_Gruppo_Base_Motori_Audio.sc) | [`01_Base_Telaio_244x244_CentauriCarbon_PLA_Nero_Gyroid25.3mf`](../../hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/01_Base_Telaio_244x244_CentauriCarbon_PLA_Nero_Gyroid25.3mf) · [`.gcode.3mf`](../../hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/01_Base_Telaio_244x244_CentauriCarbon_PLA_Nero_Gyroid25.gcode.3mf) · [`.stl`](../../hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/01_Base_Telaio_244x244.stl) | [`Base_Telaio_244x244_Ingombri_2D.dxf`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/Base_Telaio_244x244_Ingombri_2D.dxf) · [`README_Stampa_Base_ElegooSlicer_1535.md`](../../hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/README_Stampa_Base_ElegooSlicer_1535.md) |
| **Tavole Tecniche 2D ISO A3 + BOM (`TAV_01..06`)** | [`03_Assiemi/`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/) (`SUB_01..05`) | [`Render_3D_Fasi/`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Render_3D_Fasi/) | [`TAV_01..06 PNG`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/) |
| **Ruota Folle A.V.O. `Cat.EN220 D.040`** | [`COM_02_Ruota_Folle_AVO_EN220_D40.sc`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/COM_02_Ruota_Folle_AVO_EN220_D40.sc) · [`PRT_05`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/PRT_05_Supporto_Ruota_Folle_AVO.sc) | [`SUB_02`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/SUB_02_Gruppo_RuotaFolle_Piano1_Batterie.sc) | [`TAV_02`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_02_Montaggio_RuotaFolle_Piano1_Batterie.png) |
| **Gimbal Tilt OAK-D + ReSpeaker 3 Strati** | [`PRT_13..22`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/01_Parti_Stampabili/) · [`COM_09..10`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/02_Parti_Commerciali/Elettronica_e_Meccanica/) | [`SUB_04`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/03_Assiemi/SUB_04_Gruppo_Sensori_Frontali_Gimbal_ReSpeaker.sc) | [`TAV_04`](../../hardware/cad_3d_v2/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_04_Montaggio_Gimbal_Camera_e_ReSpeaker.png) |
| **Stazione di Ricarica + Stampo Cemento + AprilTag** *(archivio locale SolidCraft/Blender)* | [stazione_ricarica_marcus.sc](file:///D:/LUCA/marcus/3D/Solidcraft/stazione_ricarica_marcus.sc) · [apriltag_36h11_id0_80mm_multicolore.sc](file:///D:/LUCA/marcus/3D/Solidcraft/apriltag_36h11_id0_80mm_multicolore.sc) | [stazione_ricarica_marcus_stampabile.3mf](file:///D:/LUCA/marcus/3D/Solidcraft/stazione_ricarica_marcus_stampabile.3mf) · [marcus_mandalorian.blend](file:///D:/LUCA/marcus/3D/Blender_Pipeline/02_blender_scenes/marcus_mandalorian.blend) | [stazione_ricarica_marcus.step](file:///D:/LUCA/marcus/3D/Solidcraft/stazione_ricarica_marcus.step) |

---

## 7. Checklist Prossime Modifiche Prima della Stampa Finale

- [x] **Sostituire ruota folle con A.V.O. `Cat.EN220 D.040` + base inferiore 100% piana** (`MOTOR_X = ±75`, `MOTOR_Y = -55`, `CASTER_Y = +78.0`, verificato B-Rep `0 interferenze` anche su rotazione 360°!).
- [x] **Eliminati tutti i corpi non solidi (0 open bodies) e nascosti schizzi/costruzioni davanti alla camera** (`rplidar_c1_real.sc` + `oak_d_lite_solid.sc` solidificati, `open_bodies_skipped = 0` su 260 corpi).
- [x] **Base ridimensionata a `244 × 244 mm` con smussi `26 mm` + 3MF centrato per Elegoo Centauri Carbon (`Base_Telaio_Pronta_CentauriCarbon.3mf`) + Tavole 2D ISO A3 con BOM e pallinatura inserti.**
- [x] **Gimbal motorizzato Tilt OAK-D Lite su 2° servo SG90 (`-25°..+35°`)** con quadrilatero articolato 1:1, 5 parti stampabili piane e verificato B-Rep a `0 interferenze` su 103 corpi!
- [x] **Aggiunti i 2 fori + inserti M3×5.7 (`X = ±42 mm, Z = 31 mm`)** sul paraurti anteriore di `Corazza_Inferiore_250x250` per imbullonare direttamente `Modulo_Freccia_Robot`.
- [x] **Restyling estetico Star Wars Mandalorian in Blender 5.3** con pipeline automatica tracciata e 5 file `.3mf` multicolore Canvas (`Nero / Grigio Beskar / Arancione / Bianco`).
- [ ] **Confermare scelta inserti M2.5:** se si acquista il kit `HAOYULUO` (`OD 3.5 mm`), aggiornare i 10 fori pilota M2.5 nel CAD da `Ø 3.5 mm` a **`Ø 3.1 mm`**.
- [ ] **Verificare col calibro il `C-C1-09 6P`** all'arrivo e, se diverso da `26.0 × 6.5 × 5.5 mm`, rigenerare solo le 2 cartucce `Inserto_Pogo_Robot` e `Inserto_Pogo_Base`.
