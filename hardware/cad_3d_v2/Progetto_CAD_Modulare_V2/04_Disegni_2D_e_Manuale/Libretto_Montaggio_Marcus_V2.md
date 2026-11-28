# Libretto di Montaggio Meccanico — Marcus Robot V2 (Progetto CAD Modulare)

- **File `.sc` modulari univoci:** `63` (`30` stampabili + `14` moduli commerciali + `19` viteria/inserti/distanziali)
- **Occorrenze totali nell'assieme:** `321` (`42` stampabili + `21` moduli + `8` distanziali + `114` inserti + `136` viti)
- **Tavole 2D SolidCraft:** [Tavole_2D_Montaggio_Viteria_Marcus_V2.pdf](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D_Montaggio_Viteria_Marcus_V2.pdf)

## 3. Fase 1 - Base Telaio, Motori, Waveshare, Audio & Colonne L1

1. Posizionare a caldo i **26 inserti ottone M3x5.7**: 8 nei fori motori (dall'alto a filo Z=10.5), 4 sulle torrette Waveshare (Z=24.5), 2 frontali sul supporto cassa audio (+Y), e 12 alle due estremita' delle 4 colonne L1 + 2 colonne Caster.
2. Fissare i **2 motori JGB37-520** (SX e DX specchiati) usando **8 viti M3x8 ISO 7380** a testa bombata dall'alto (2.5 mm staffa + 5.5 mm nell'inserto).
3. Montare la scheda **Waveshare General Driver** ruotata di 180 gradi rispetto all'asse Y (sfruttando lo scarico rettangolare per il modulo inferiore) con **4 viti M3x6 DIN 912**.
4. Inserire la **Mini Cassa Audio** nell'alloggiamento anteriore e serrarla con **2 viti M3x8 DIN 912**.
5. Dal lato inferiore piano della Base (lamature D6.4), avvitare dal basso verso l'alto le **4 colonne L1 (55.5 mm)** e le **2 colonne Caster (43.5 mm)** con **6 viti M3x8 DIN 912**.

> **Controllo Fase 1:** Verificare che tutte le teste M3 sotto la Base siano completamente incassate sotto il piano Z=0 e che le ruote motrici girino libere nei passaruota.

- Tavola 2D: [TAV_01_Montaggio_Base_Motori_Audio.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_01_Montaggio_Base_Motori_Audio.png)
- Render 3D: [Render_Fase_01_Base_Motori.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Render_3D_Fasi/Render_Fase_01_Base_Motori.png)

## 4. Fase 2 - Ruota Folle AVO D.040, Piano 1 & Torre Batterie

1. Nella piastra **Supporto Ruota Folle AVO** inserire a caldo **4 inserti M4x8.1** sul lato inferiore e **4 inserti M3x5.7** sul lato superiore (Z=66).
2. Fissare la ruota piroettante **A.V.O. Cat.EN220 D.040** (interasse 27x27 mm) al supporto mediante **4 viti M4x8 DIN 912**.
3. Appoggiare il gruppo ruota sulle 2 colonne Caster (Z=54) e serrare dall'alto con **2 viti M3x10 DIN 912** nelle rispettive lamature; verificare la rotazione libera a 360 gradi nel pozzetto da D82 mm.
4. Inserire **8 inserti M3x5.7** nelle torrette del **Piano 1 Potenza** e fissare i **2 convertitori Step-Down** con **8 viti M3x6 DIN 912**.
5. Posizionare il Piano 1 sopra le 4 colonne L1 e il Supporto Ruota Folle, bloccandolo con **8 viti M3x10 DIN 912**.
6. Assemblare la torre monolitica dei **3 pacchi batteria 18650 BMS** utilizzando **8 distanziali esagonali in ottone M3x25 F-F**: fissare dal basso sotto il Piano 1 con **4 viti M3x8 ISO 7380** (lamate) e chiudere in sommita' con **4 viti M3x6 DIN 912**.

> **Controllo Fase 2:** Appoggiare il telaio su un piano d'officina: le due ruote motrici e la ruota folle AVO D.040 devono toccare a filo senza gioco o dondolamento.

- Tavola 2D: [TAV_02_Montaggio_RuotaFolle_Piano1_Batterie.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_02_Montaggio_RuotaFolle_Piano1_Batterie.png)
- Render 3D: [Render_Fase_02_RuotaFolle_Piano1.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Render_3D_Fasi/Render_Fase_02_RuotaFolle_Piano1.png)

## 5. Fase 3 - Piani 2-3, Doppio Hub USB3, Raspberry Pi 5 / Hailo & SSD

1. Inserire a caldo gli inserti M3 nelle **4 colonne L2 (47 mm)**, nelle **4 colonne L3 (2x48 mm + 2x41 mm)** e gli **8 inserti M2.5x5.7** nei 4 distanziali stack Hub USB3 (21.4 mm).
2. Montare le 4 colonne L2 sul Piano 1 dal basso con **4 viti M3x10 DIN 912**.
3. Sul **Piano 2** installare 2 inserti M3 frontali per la staffa sensori; montare la coppia di **Hub USB3 Yahboom** fissando l'Hub inferiore + i 4 distanziali dal basso con **4 viti M2.5x10 DIN 912** e l'Hub superiore dall'alto con **4 viti M2.5x6 DIN 912**.
4. Chiudere il Piano 2 sulle colonne L2 (**4x M3x10 DIN 912**), quindi montare le 4 colonne L3 (posteriori piu' corte da 41 mm, anteriori da 48 mm) dal basso con **4x M3x10 DIN 912**.
5. Fissare il **Piano 3** alle colonne L3 con **4x M3x10 DIN 912**. Montare il blocco **Raspberry Pi 5 + AI HAT+ Hailo-10H** con **4x M2.5x12 DIN 912** dal basso e **4x M2.5x6 DIN 912** superiori.
6. Inserire 2 inserti M3 sui montanti SSD posteriori del Piano 3 e fissare la **Culla SSD Esterno USB-C** con **2x M3x8 DIN 912**.

> **Controllo Fase 3:** Controllare lo scorrimento cavi tra i tagli passacavo laterali dei Piani 1-3 e l'allineamento delle porte USB del RPi5 verso la feritoia destra.

- Tavola 2D: [TAV_03_Montaggio_Piano2_Piano3_Compute.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_03_Montaggio_Piano2_Piano3_Compute.png)
- Render 3D: [Render_Fase_03_Piano2_Piano3_Compute.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Render_3D_Fasi/Render_Fase_03_Piano2_Piano3_Compute.png)

## 6. Fase 4 - Staffa Frontale, Pod ReSpeaker & Gimbal Tilt OAK-D

1. Preparare nella **Staffa Frontale** i 2 inserti M3 anteriori (attacco pod) e i 2 inserti M2 sulla parete destra per il servo camera SG90; fissare la Staffa tra Piano 2 e Piano 3 con **4 viti M3x8 DIN 912**.
2. Assemblare il pod acustico 3-strati ReSpeaker: inserire la schiuma (Strato 2) nel guscio (Strato 1), inserire la culla TPU (Strato 3) con 2 inserti M2, fissare la scheda **ReSpeaker Lite** con **2 viti M2x6 DIN 912** e chiudere il Baffle TPU frontale con **2x M2.5x6 ISO 7380** negli inserti M2.5 dello Strato 1.
3. Montare il gruppo Pod ReSpeaker sulle orecchie frontali della Staffa con **2 viti M3x8 DIN 912**.
4. Fissare il secondo **Micro Servo SG90 (Camera Tilt)** nella finestra destra della Staffa usando **2 viti M2x6 DIN 912**.
5. Montare la **OAK-D Lite** sulla **Culla Tilt** tramite **2 viti M4x10 ISO 7380** nei fori VESA-75 posteriori (non forzare oltre battuta).
6. Inserire la Culla nei fori Ø5.4 della Staffa: bloccare il perno SX con **Rondella + 1x M2x6 DIN 912**; calettare sul lato DX la **Leva D-Shaft (1x M2x6)**, la **Squadretta SG90 (1x M2x6)** (con servo centrato a 0 deg) e collegare la **Biella arancione** con **2x M2x6 DIN 912**.

> **Controllo Fase 4:** Muovere delicatamente o testare il servo SG90 verificando la corsa libera del quadrilatero (-25 deg / +35 deg) senza urti contro i montanti o l'elmo.

- Tavola 2D: [TAV_04_Montaggio_Gimbal_Camera_e_ReSpeaker.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_04_Montaggio_Gimbal_Camera_e_ReSpeaker.png)
- Render 3D: [Render_Fase_04_Gimbal_ReSpeaker.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Render_3D_Fasi/Render_Fase_04_Gimbal_ReSpeaker.png)

## 7. Fase 5 - Corazza Inferiore, Calotte Elmo, HC-SR04P, Antenna & RPLIDAR

1. Inserire a caldo nella **Corazza Inferiore** gli 8 inserti M3 inferiori, i 4 inserti M3 superiori (per l'elmo) e i 2 inserti M3 frontali per i pogopin di ricarica. Calzare la corazza sulla Base e fissarla dal basso con **8 viti M3x8 DIN 912**.
2. Nella **Calotta Elmo Posteriore** installare 2 inserti M2 per il servo antenna SX, 2 inserti M2 per il sensore ultrasuoni posteriore e 2 inserti M3 sulla corona superiore. Fissare il **Micro Servo SG90 Antenna SX** (**2x M2x6**) e l'**HC-SR04P Posteriore** (**2x M2x6 DIN 912**). Inserire l'**Anello Rosso DX** nel mozzo destro.
3. Nella **Calotta Elmo Anteriore** inserire il **Diffusore traslucido RGB 0.60 mm** nella sede interna dietro alla 'M', poi montare **HC-SR04P Anteriore** (**2x M2x6 DIN 912**), i 6 inserti M3 lungo le flange di giunzione e i 2 inserti M3 superiori.
4. Appoggiare le due calotte sulla Corazza Inferiore e fissarle dall'alto utilizzando le 4 **lamature verticali D11 mm** con chiave a brugola lunga da 2.5 mm e **4 viti M3x10 DIN 912**; serrare quindi le **6 viti M3x14 DIN 912** lungo la giunzione anteriore-posteriore.
5. Montare la **Punta Rossa** sull'**Antenna Espressiva SX** e fissarla al millerighe del servo SG90 SX (orientamento +15 deg) con **1 vite M2x8 DIN 912**.
6. Fissare la **Piattaforma LiDAR Aperta** sulla sommita' dell'elmo con **4 viti M3x10 DIN 912**, far passare il cavo USB-C nell'asola posteriore e montare lo scanner **SLAMTEC RPLIDAR C1** con **4 viti M2.5x8 ISO 7380**.

> **Controllo Fase 5:** Controllare che la camera OAK-D Lite risulti centrata nella visiera (zero parti davanti alle lenti) e che l'antenna resti almeno 30 mm sotto il piano laser del LiDAR.

- Tavola 2D: [TAV_05_Montaggio_Corazza_Elmo_Antenna_Lidar.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_05_Montaggio_Corazza_Elmo_Antenna_Lidar.png)
- Render 3D: [Render_Fase_05_Corazza_Elmo_Lidar.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Render_3D_Fasi/Render_Fase_05_Corazza_Elmo_Lidar.png)

## 8. Fase 6 - Verifica Finale Assieme Generale Marcus V2

1. Eseguire il controllo visivo completo dei 5 sottogruppi montati secondo la Tavola Generale **TAV-06**.
2. Verificare la continuita' di alimentazione 12V / 5V tra Pacchi Batterie, Step-Down, Waveshare e Raspberry Pi 5 prima di collegare la logica.
3. Confermare la corsa di entrambi i micro-servi SG90 (Tilt OAK-D e Antenna SX) via software prima di chiudere definitivamente le viti di giunzione elmo.

> **Controllo Fase 6:** Robot Marcus V2 pronto per il collaudo elettrico, calibrazione IMU/odometria e test navigazione Nav2/RPLIDAR C1.

- Tavola 2D: [TAV_06_Assieme_Generale_Marcus_V2.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Tavole_2D/TAV_06_Assieme_Generale_Marcus_V2.png)
- Render 3D: [Render_Fase_06_Assieme_Generale.png](file:///D:/LUCA/marcus/3D/Progetto_CAD_Modulare_V2/04_Disegni_2D_e_Manuale/Render_3D_Fasi/Render_Fase_06_Assieme_Generale.png)

