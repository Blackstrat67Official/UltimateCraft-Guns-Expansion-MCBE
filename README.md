# UltimateCraft: Guns Expansion (MCBE)

Addon per Minecraft Bedrock 26.0 o successivo: 40 armi con modelli 3D, impugnate dalle braccia della skin del giocatore. Nessun esperimento da attivare.

**Stato: beta.** I file pronti da installare sono nelle [Releases](../../releases): apri il `.mcaddon` con Minecraft e attiva i due pacchetti nel mondo.

![Catalogo](docs/catalogo.png)

Anteprima calcolata dai modelli, non uno screenshot del gioco:

![Prima persona](docs/prima-persona.png)

## Comandi

| Azione | Come |
|---|---|
| Sparare | Usa / tieni premuto (pulsante "Spara" sul telefono) |
| Mirare | Accovacciati |
| Ricaricare | Colpo a vuoto, oppure caricatore vuoto |
| Mossa speciale (armi bianche) | Usa |
| Avere le armi | `/arsenale:kit <gruppo>` con i trucchi attivi: `pistole`, `mitragliette`, `assalto`, `precisione`, `pompa`, `pesanti`, `mischia` |

## Cartelle

- `packs/` i due pacchetti, generati: non modificarli a mano, tranne `scripts/config.js` per provare i valori.
- `generator/` il codice Python che crea modelli, texture, animazioni, suoni e pacchetti. `python3 generator/costruisci.py` ricrea `packs/` e il `.mcaddon` in `dist/` (servono numpy, numba, opencv-python e ffmpeg).
- `generator/verifica_pose.py` controlla che le animazioni esportate mettano arma e braccia dove previsto.

## Compatibilità

Il pacchetto sostituisce `controller.render.player.first_person` per mostrare le braccia della skin e aggiunge un riquadro a `ui/hud_screen.json`: altri addon che toccano le stesse parti possono andare in conflitto.
