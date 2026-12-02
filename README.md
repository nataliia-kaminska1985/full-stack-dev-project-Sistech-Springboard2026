# 🎮 Tris (Tic-Tac-Toe) in Python

Un semplice gioco del **Tris** con interfaccia grafica, fatto in **Python** e **Tkinter**.
Puoi giocare contro il computer oppure con un'altra persona.
Il gioco salva anche le statistiche delle partite.

Progetto finale del corso **Full Stack Developer – Springboard 2026 (Sistech)**.

---

## ✨ Funzionalità

- **3 livelli** contro il computer:
  | Livello | Come gioca il computer |
  |---|---|
  | Facile | Sceglie una cella a caso |
  | Medio | Se può vincere, vince. Se tu puoi vincere, ti blocca |
  | Difficile | Usa l'algoritmo **Minimax**: è quasi impossibile batterlo |
- **Modalità 2 giocatori**: due persone giocano sullo stesso computer (X e O, a turno).
- **Punteggio** in tempo reale: vittorie di X, vittorie di O e partite giocate.
- **Statistiche salvate** in un file CSV (`tris_stats.csv`) sul Desktop: **una riga per ogni livello giocato**.
  Quando cambi livello, le partite del livello precedente vengono salvate e il punteggio riparte da zero.
- **Finestra "Statistiche"**: una tabella con tutte le sessioni salvate e con la sessione in corso.
  Colonne: ID, Livello, X, O, **Pareggi**, Partite, Data.

---

## 🛠️ Tecnologie

- **Python 3**
- **Tkinter** – per l'interfaccia grafica (finestra, bottoni)
- **ttk.Treeview** (modulo `ttk` di Tkinter) – per la tabella delle statistiche
- **csv** (modulo di Python) – per salvare e leggere le statistiche
- **Git e GitHub** – per il codice

---

## 📁 Struttura del progetto

```
full-stack-dev-project-Sistech-Springboard2026/
├── main.py           # avvia il gioco
├── back-end/
│   ├── game.py       # logica del Tris (tabellone, mosse, vittoria)
│   ├── player.py     # giocatori: umano e computer (3 livelli)
│   ├── stats.py      # salvataggio e lettura delle statistiche (CSV)
│   └── main.py       # versione del gioco per il terminale
└── front-end/
    └── gui.py        # interfaccia grafica con Tkinter
```

---

## ▶️ Come avviare il gioco

1. Installa **Python 3** (Tkinter è già incluso).
2. Scarica il progetto:
   ```bash
   git clone https://github.com/nataliia-kaminska1985/full-stack-dev-project-Sistech-Springboard2026.git
   cd full-stack-dev-project-Sistech-Springboard2026
   ```
3. Avvia il gioco:
   ```bash
   python main.py
   ```

---

## 🕹️ Come si gioca

1. Scegli il livello: **Facile**, **Medio**, **Difficile** oppure **2 giocatori**.
2. Clicca su una cella per mettere il tuo simbolo (**X**).
3. Vince chi fa **3 simboli in fila** (orizzontale, verticale o diagonale).
4. **Nuova partita** – inizia una nuova partita.
5. **Statistiche** – apre la tabella con i risultati.
6. **Fine gioco** – salva le statistiche e chiude il gioco.

---

## 📊 Statistiche

I risultati vengono salvati nel file `tris_stats.csv` sul Desktop:
- quando **cambi livello** (si salvano le partite del livello precedente);
- quando **chiudi il gioco** con "Fine gioco" o con la X della finestra.

Ogni livello giocato ha la sua riga, così è facile confrontare i risultati.

> ⚠️ Se fermi il programma dal terminale (`Ctrl + C`), le partite della sessione in corso non vengono salvate.

| Colonna | Significato |
|---|---|
| `game_id` | Numero della riga (sessione di gioco su un livello) |
| `game_mode` | Livello o modalità (facile, medio, difficile, 2giocatori) |
| `human_score` | Vittorie di X |
| `human_symbol` | Simbolo del giocatore (X) |
| `computer_score` | Vittorie di O |
| `computer_symbol` | Simbolo del computer o del secondo giocatore (O) |
| `draws` | Pareggi |
| `total_games` | Partite giocate |
| `timestamp` | Data e ora di chiusura |

I pareggi vengono calcolati dal gioco: `pareggi = partite - vittorie X - vittorie O`.

Il file usa il **punto e virgola (`;`)** come separatore, così si apre bene in **Excel** italiano.
Il file è pronto anche per l'analisi dei dati, per esempio con Python:

```python
import pandas as pd
df = pd.read_csv("tris_stats.csv", sep=";")
```

---

## 👩‍💻 Autrice

**Nataliia Kaminska** – Full Stack Developer (junior)
GitHub: [nataliia-kaminska1985](https://github.com/nataliia-kaminska1985)
