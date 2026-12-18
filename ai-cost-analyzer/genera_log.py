"""
Genera un file CSV FINTO con i log di utilizzo API AI di una startup immaginaria.
Nessun dato reale: serve solo per allenarsi con l'analisi dei costi.

Uso:  python genera_log.py
Output: data/api_logs.csv
"""

import csv
import random
from datetime import datetime, timedelta

# Seed fisso: ogni volta che lanci lo script ottieni gli STESSI numeri (utile per confrontare risultati)
random.seed(42)

# --- 1. LISTINO PREZZI (dollari per 1 milione di token) ---
# Prezzi Anthropic di listino (dicembre 2026). Da ricontrollare prima di usarli per stime reali.
PREZZI = {
    "claude-opus-5-5":   {"input": 4.00, "output": 20.00},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00},
    "claude-haiku-5-5":  {"input": 0.10, "output": 0.50},
}

# --- 2. LE FUNZIONALITÀ DELL'APP DELLA STARTUP ---
# Per ognuna: quale modello usa oggi, quante chiamate al giorno, quanti token tipicamente,
# e quanto è lungo il "prompt di sistema" (istruzioni fisse ripetute a ogni chiamata).
FUNZIONALITA = {
    "chatbot_supporto": {
        "modello": "claude-sonnet-5-5", "chiamate_giorno": 40,
        "input": (800, 3000), "output": (150, 600), "system_prompt": 1500,
    },
    "classificazione_ticket": {
        # Spreco voluto: un compito semplice fatto con il modello più caro -> occasione di "model routing"
        "modello": "claude-opus-5-5", "chiamate_giorno": 60,
        "input": (300, 900), "output": (5, 30), "system_prompt": 600,
    },
    "riassunto_email": {
        "modello": "claude-sonnet-5-5", "chiamate_giorno": 25,
        "input": (1000, 5000), "output": (100, 400), "system_prompt": 400,
    },
    "generazione_report": {
        "modello": "claude-opus-5-5", "chiamate_giorno": 4,
        "input": (8000, 30000), "output": (2000, 6000), "system_prompt": 2500,
    },
}

GIORNI = 30
VOLUME = 5  # moltiplicatore del traffico: alzalo per simulare un'azienda più grande
INIZIO = datetime(2026, 11, 1)
GIORNO_PICCO = 18  # un bug fa partire il chatbot in loop: 6x chiamate (anomalia da scovare)


def costo(modello, token_in, token_out):
    """Costo di una chiamata in dollari."""
    p = PREZZI[modello]
    return token_in / 1_000_000 * p["input"] + token_out / 1_000_000 * p["output"]


righe = []
for g in range(GIORNI):
    giorno = INIZIO + timedelta(days=g)
    weekend = giorno.weekday() >= 5
    for nome, f in FUNZIONALITA.items():
        n = f["chiamate_giorno"] * VOLUME
        if weekend:
            n = n // 3  # nel weekend si lavora meno
        if g + 1 == GIORNO_PICCO and nome == "chatbot_supporto":
            n *= 6
        n = max(1, int(n * random.uniform(0.8, 1.2)))  # un po' di variabilità casuale

        for _ in range(n):
            ora = giorno + timedelta(seconds=random.randint(8 * 3600, 20 * 3600))
            # token in input = prompt di sistema fisso + testo variabile dell'utente
            tin = f["system_prompt"] + random.randint(*f["input"])
            tout = random.randint(*f["output"])
            righe.append({
                "timestamp": ora.strftime("%Y-%m-%d %H:%M:%S"),
                "funzionalita": nome,
                "modello": f["modello"],
                "token_input": tin,
                "token_output": tout,
                "token_system_prompt": f["system_prompt"],  # già incluso in token_input
                "costo_usd": round(costo(f["modello"], tin, tout), 6),
            })

righe.sort(key=lambda r: r["timestamp"])

with open("data/api_logs.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=righe[0].keys())
    writer.writeheader()
    writer.writerows(righe)

print(f"Creato data/api_logs.csv con {len(righe)} righe")
print(f"Spesa totale simulata: ${sum(r['costo_usd'] for r in righe):.2f}")
