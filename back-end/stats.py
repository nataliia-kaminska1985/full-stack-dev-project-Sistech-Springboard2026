import csv
from datetime import datetime
from pathlib import Path

# Intestazione (header) del file CSV
HEADER = ["game_id", "game_mode", "human_score", "human_symbol",
          "computer_score", "computer_symbol", "draws", "total_games", "timestamp"]


def getDesktopPath():
    # Su Windows il Desktop a volte e' dentro OneDrive
    onedrive_desktop = Path.home() / "OneDrive" / "Desktop"
    if onedrive_desktop.exists():
        return onedrive_desktop
    return Path.home() / "Desktop"


STATS_FILE = getDesktopPath() / "tris_stats.csv"


def getNextGameId():
    # Se il file non esiste ancora, la prima partita ha id 1
    if not STATS_FILE.exists():
        return 1
    with open(STATS_FILE, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    # rows contiene l'header + tutte le righe salvate
    return len(rows)




def saveStats(game_mode, human_score, human_symbol, computer_score, computer_symbol, total_games):
    draws = total_games - human_score - computer_score  # pareggi
    game_id = getNextGameId()
    file_exists = STATS_FILE.exists()

    # "a" = append: aggiunge una riga in fondo, senza cancellare le precedenti
    with open(STATS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")  # ; perché Excel italiano separa le colonne con ;
        if not file_exists:
            writer.writerow(HEADER)  # l'header si scrive solo la prima volta
        writer.writerow([game_id, game_mode, human_score, human_symbol,
                         computer_score, computer_symbol, draws, total_games,
                         datetime.now().strftime("%Y-%m-%d %H:%M:%S")])


def loadStats():
    # Legge tutte le partite salvate (senza l'header)
    if not STATS_FILE.exists():
        return []
    with open(STATS_FILE, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter=";"))
    return rows[1:]  # salta la prima riga (header)
