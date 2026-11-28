# Stampa 3D Base Telaio 244x244 - Elegoo Centauri Carbon + Canvas (Elegoo Slicer 1.5.3.5)

## File Generati in questa Cartella
1. `01_Base_Telaio_244x244_CentauriCarbon_PLA_Nero_Gyroid25.3mf` — Progetto nativo Elegoo Slicer 1.5.3.5 completo di geometria centrata a `(128, 128, 0)`, stampante **Elegoo Centauri Carbon 0.4 nozzle**, supporto Canvas attivo (`Slot 1 = PLA Nero #161616`), profilo processo strutturale e piatto Textured PEI.
2. `01_Base_Telaio_244x244.stl` — Mesh STL pura (dimensioni `244.0 x 244.0 x 38.5 mm`, fondo piano `Z=0.0`, `25148` triangoli).
3. `Preset_Process_Marcus_ECC_04_PLA_Gyroid25.json` & `Preset_Filament_Marcus_ECC_PLA_Nero.json` — Profili importabili separatamente in Elegoo Slicer (`File -> Importa -> Importa Configurazioni`).

## Verifica Posizionamento Piatto 256x256 mm
- Area occupata su piatto: `X = [6.0, 250.0] mm`, `Y = [6.0, 250.0] mm`
- Distanza minima dalla zona di esclusione (`246x0..256x20`): **`6.04 mm`** (zero collisioni!)
- **Prime Tower:** disabilitata su questa piastra monocolore per mantenere tutto il perimetro libero.
- **Brim:** `no_brim` (evita l'allarme zona di esclusione che scatta con `auto_brim` 5 mm).

## Parametri Ottimizzati (Ugello 0.4 mm · PLA Nero · Base Strutturale)
| Parametro | Valore | Motivazione Tecnica |
|---|---|---|
| Altezza Strato | `0.20 mm` (1° strato `0.20 mm`) | Ottimo compromesso resistenza/tempi |
| Riempimento | **Giroide (`gyroid`) al `25%`** | Rigidezza isotropa X/Y anti-flessione sotto carico batterie |
| Pareti (`wall_loops`) | **`4` giri (~1.68 mm)** | Spessore robusto attorno ai 14 inserti ottone M3 a caldo |
| Top / Bottom Layers | `5` top / `5` bottom (`1.0 mm`) | Base inferiore rigida senza deformazioni |
| Generatore Pareti | `Arachne` + `Precise outer wall` | Massima precisione sui fori pilota Ø3.4 / Ø4.0 mm |
| Compensazione Zampa Elefante | `0.15 mm` | Evita bavature nelle lamature inferiori Ø6.4 mm |
| Compensazione Fori XY | `+0.05 mm` | Tolleranza precisa per viti M3 passanti |
| Supporti | **Disabilitati (`0`)** | Fondo 100% piano a `Z=0` |
| Temperatura Ugello PLA | `220 °C` (1° strato) / `215 °C` | Adesione inter-layer ottimale in camera chiusa |
| Temperatura Piatto Textured PEI | `60 °C` costante + Ventola Aux `0%` | Previene il distacco agli spigoli su impronta ampia `244x244` |
| Velocità | 1° strato `45 mm/s`, Parete est `120 mm/s`, Infill `220 mm/s` | Geometria pulita senza ringing sugli spigoli |
| Slot Canvas | Slot 1 (`#161616` Elegoo PLA Nero) | Mappatura diretta su Canvas |
