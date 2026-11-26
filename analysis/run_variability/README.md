# Variabilità delle cinque run

[Riepilogo](Riepilogo_variabilita.md) · [Statistiche complete CSV](variabilita.csv) · [Medie di run](tempi_per_replica.csv)

Dalla radice della repository:

```bash
python3 analysis/grafici/prepara_dati_grafici.py --data-root .
python3 analysis/run_variability/analizza_variabilita.py analysis/grafici/dati_grafici/tempi_per_replica.csv analysis/run_variability
```

L'analisi usa esclusivamente le 6.450 richieste temporali definitive, esclude i warm-up e calcola per ogni task, modalità, condizione e metrica: media, deviazione standard campionaria, minimo, massimo e coefficiente di variazione delle cinque medie di run. Include sia E2E sia processing. Per B sono separate le lunghezze 1/3/5; per C i livelli L1–L5.

Il CV E2E osservato è inferiore all'1,4% in tutte le condizioni. Questo non è un test di significatività o equivalenza e non giustifica a posteriori il numero originario di repliche. Per A la differenza tra modalità è confrontabile con la dispersione; per B e C gli intervalli min–max delle medie di run non si sovrappongono nelle condizioni osservate. I risultati delle risorse appartengono a una campagna distinta.

I comandi rigenerano solo dati derivati; i CSV originali non vengono modificati.
