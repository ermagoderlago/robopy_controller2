# Engineering Change Orders - Meccanica, CAD 3D & Stampa

Questo documento traccia tutte le modifiche ingegneristiche (ECO) relative ai modelli CAD 3D SolidCraft, alle parti stampabili, all'hardware meccanico/commerciale, alle tavole 2D e ai profili di slicing di Marcus.

---

## 📈 ECO-2026-11-28-001: Architettura CAD 3D Modulare V2, Tavole 2D Native, Pipeline Stampa Centauri Carbon & Governance DFMEA Meccanica
* **Stato:** ✅ **Completato (CAD V2, Tavole 2D, Libretto & Base G-code Verificati — Azioni Aperte Pre-Stampa Tracciate in `IMP-MECH-001`)**
* **Autore:** Luca S. & Antigravity Engine
* **Descrizione:** Trasformazione del progetto meccanico monolitico V4.4 in un'architettura CAD modulare a file singoli (`63` parti `.sc`, `5` sotto-assiemi `SUB_01..05`, `1` assieme generale da `321` occorrenze), produzione delle tavole 2D ISO A3 con distinta base e pallinatura nativa SolidCraft, generazione del libretto di montaggio illustrato, qualifica dello slicing CLI su **Elegoo Slicer 1.5.3.5** per **Centauri Carbon + Canvas** e integrazione completa nel repository GitHub `robopy_controller2` sotto governance `SPEC-08` + DFMEA (`FM-MECH-001..014`).
* **Modifiche apportate:**
  * **Importazione & Strutturazione CAD in Repo (`hardware/cad_3d_v2/`):**
    * Copiato integralmente `Progetto_CAD_Modulare_V2/` (`87` file, `95.52 MB`): `30` parti stampabili (`PRT_01..PRT_30`), `14` moduli commerciali (`COM_01..COM_14`), `19` elementi viteria/inserti/distanziali, `5` sotto-assiemi (`SUB_01..05`), `Assieme_Generale_Marcus.sc`, `6` tavole 2D PNG ISO A3 (`TAV_01..06`, tutte verificate `drawing.check findings=0`), `TAV_06_Assieme_Generale_Schema.sc`, `Base_Telaio_244x244_Ingombri_2D.dxf`, `Tavole_2D_Montaggio_Viteria_Marcus_V2.pdf`, `Libretto_Montaggio_Marcus_V2.pdf/.md` e `6` render 3D ISO delle fasi.
    * Copiati i `6` file di stampa verificati per la Base in `hardware/cad_3d_v2/stampa_3d_elegoo_centauri_carbon/ver_2/`: STL (`244 × 244 × 38.5 mm`, `25 148` triangoli), `.3mf` centrato a `(128, 128, 0)` con distanza `6.0415 mm` dalla zona di esclusione, `.gcode.3mf` affettato via CLI (`192` layer, `212.72 g`, `23 779 s`, gyroid `25%`, `4` pareti, `no_brim`), preset JSON e `README_Stampa_Base_ElegooSlicer_1535.md`.
  * **Governance & Documentazione Antigravity:**
    * Creata scheda tecnica vincolante [`docs/specs/SPEC-08_mechanical_cad_and_hardware.md`](../specs/SPEC-08_mechanical_cad_and_hardware.md) e registrata in `SPECS_ROUTING.yaml`, `INDEX_SCHEDE_TECNICHE.md`, `GEMINI.md` e `marcus_core_rules.md`.
    * Creata la guida strutturale machine-readable [`docs/hardware/MARCUS_3D_MODELS_ARCHITECTURE.md`](../hardware/MARCUS_3D_MODELS_ARCHITECTURE.md) e aggiornata la distinta acquisti/specifiche [`docs/hardware/MARCUS_BOM_ACQUISTI_E_SPECIFICHE_3D.md`](../hardware/MARCUS_BOM_ACQUISTI_E_SPECIFICHE_3D.md) con link relativi compatibili con GitHub online.
    * Aggiornato [`sync_marcus.sh`](../../sync_marcus.sh) per escludere `hardware/` dal forward-sync verso la SSD del Raspberry Pi 5.
  * **Analisi DFMEA Meccanica & Sezione Dedicata (`FM-MECH-001..014`):**
    * Aggiunti `14` failure mode meccanici e di stampabilità/hardware in [`fmea/dfmea.yaml`](../../fmea/dfmea.yaml) (`9` mitigati/chiusi in sede CAD/slicing, `5` aperti di verifica pre-stampa/pre-montaggio raccolti in [`docs/improvements/IMP-MECH-001_mechanical_cad_hardening.md`](../improvements/IMP-MECH-001_mechanical_cad_hardening.md)).
    * Aggiornato [`fmea/calculate_and_report_fmea.py`](../../fmea/calculate_and_report_fmea.py) per generare in [`fmea/FMEA_EXECUTIVE_REPORT.md`](../../fmea/FMEA_EXECUTIVE_REPORT.md) la **sezione dedicata alle parti meccaniche, modelli solidi 3D e componenti hardware**.
* **Impatto & Rischi Residui:** Il modello di sicurezza elettrica della torre BMS (`FM-MECH-011`, $S=9$) resta `REVISION_MANDATORY` con rischio residuo basso ($RPN=18$); restano aperti a RPN medio (`60–96`) il controllo diametro inserti M2.5 (`FM-MECH-004`), la verifica termica PLA vicino Step-Down/RPi5 (`FM-MECH-006`), i limiti software + cavo morbido per gimbal SG90 (`FM-MECH-007`), la sincronizzazione cinematica `SPEC-01`/URDF (`FM-MECH-013`) e la misura al calibro del connettore `C-C1-09 6P` (`FM-MECH-014`).
