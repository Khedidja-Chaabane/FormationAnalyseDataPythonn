import csv
from pathlib import Path

DATA = Path("data") / "olist"
fichier = DATA /"olist_orders_dataset.csv"
print(fichier.exists(), fichier.suffix)

with open(fichier, encoding="utf-8") as f:
    entete = next(csv.reader(f))  # gère les "..."
print(entete[:3])  # ['order_id', 'customer_id', ...]

for p in DATA.glob("*.csv"):
    print(p.name)

#________________________________________________________________________________

station = {
    "id": 75012001,
    "ville": "Paris",
    "prix": {"Gazole": 1.72, "SP95": 1.85},
}

print(station["prix"]["Gazole"])     # 1.72
#print(station["cp"])   #erreur
print(station.get("cp", "inconnu"))  # inconnu

for carbu, p in station["prix"].items():
    print(f"{carbu:<8} {p:.2f} €")
    
    
#_______________________________

import csv, json

with open(fichier, encoding="utf-8", newline="") as f:
    lignes = list(csv.DictReader(f))
print(len(lignes), lignes[0]["order_status"])

SECOURS = Path("data") / "stations_carburants_secours.json"
with open(SECOURS, encoding="utf-8") as f:
    stations = json.load(f)["results"]  # list de dict

# Jour 2
import pandas as pd
df = pd.read_csv(fichier)