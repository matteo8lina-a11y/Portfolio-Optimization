# AI Cost Analyzer (MVP in costruzione)

Analizzatore dei costi delle API di modelli linguistici: legge i log di utilizzo,
calcola la spesa, trova anomalie e stima il risparmio da model routing e prompt caching.

**Stato:** sessione 1, dati finti generati.

## Struttura
- `genera_log.py` genera log simulati (nessun dato reale) in `data/api_logs.csv`
- `data/api_logs.csv` 30 giorni di chiamate di una startup immaginaria

## Colonne del CSV
| colonna | significato |
|---|---|
| timestamp | data e ora della chiamata |
| funzionalita | quale parte dell'app ha fatto la chiamata |
| modello | modello AI usato |
| token_input | token mandati al modello (include il prompt di sistema) |
| token_output | token generati dal modello |
| token_system_prompt | parte fissa del prompt, ripetuta a ogni chiamata (base per il caching) |
| costo_usd | costo della chiamata in dollari |
