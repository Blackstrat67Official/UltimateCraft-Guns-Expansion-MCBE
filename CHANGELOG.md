# Modifiche

## 1.2.1-beta
- Trovata nel registro errori la causa delle braccia invisibili: il file che le mostra usava variabili (`two_handed_map`, `mainhand_map_or_photo`) che esistono solo da Minecraft 26.70. Sulle versioni precedenti l'errore annullava il controllo e le braccia restavano nascoste. Ora non vengono più usate.
- Tutte le altre variabili del giocatore hanno un valore di riserva, e un controllo automatico segnala quelle che non lo hanno.

## 1.2.0-beta
- Braccia della skin invisibili: ora la loro comparsa non dipende più da un solo controllo ma da tre indipendenti, e il file che le mostra non ha più lo stesso percorso di quello di Minecraft.
- Armi più ingombranti, in prima e in terza persona: minigun circa il doppio, poi mitragliatrice, fucile .50, motosega, maglio, ascia e falce. Ritoccate anche tutte le altre.
- Minigun e motosega in terza persona sono tenute in orizzontale all'altezza dei fianchi.
- Il braccio sinistro arriva sempre al bordo dello schermo.

## 1.1.0-beta
- Corretta l'impugnatura: le armi restavano capovolte, con la fiammata sempre accesa e senza ricarica, perché le loro animazioni non partivano. Le pose ora sono in file separati e accese direttamente, e i fotogrammi di scala usano tre valori come nei file vanilla.
- Tolte le mani militari finte: in prima persona si vedono le braccia della skin.
- Nuove animazioni del giocatore per ogni arma: estrazione, impugnatura, mira, rinculo, otturatore, pompa, leva, ricarica e mosse speciali.
- Riquadro in alto a destra con l'icona dell'arma e i colpi nel caricatore su quelli di riserva.
- Nuovo nome: UltimateCraft: Guns Expansion. Gli identificativi degli oggetti non cambiano, quindi i mondi esistenti conservano le armi.

## 1.0.0
- Prima versione: 40 armi, 6 tipi di munizioni, ricette, suoni e script.
