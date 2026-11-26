# Grafici del capitolo 3

[Dati e analisi](../README.md) · [Specifiche delle nove figure](SPECIFICHE_GRAFICI.md)

Aprire la cartella che contiene genera_grafici_tesi.m in MATLAB Online, mantenendo accanto la sottocartella dati_grafici. Nel Command Window:

```matlab
genera_grafici_tesi
```

I dati derivati sono già inclusi: non servono Gazebo, Docker o un modello Vosk per generare le figure. Lo script controlla le aggregazioni, quindi esporta nove PDF, i file FIG modificabili e anteprime PNG in una cartella con data e ora. Per la tesi usare i PDF. Nell'esecuzione di riferimento con MATLAB R2026b Update 2, otto PNG erano vuoti; i nove PDF erano validi e sono stati verificati visivamente.

Per ricostruire i dati derivati, dalla radice della repository:

```bash
python3 analysis/analyze_resources.py
python3 analysis/grafici/prepara_dati_grafici.py --data-root .
```

Questi comandi sovrascrivono le tabelle derivate e non modificano le misure originali. Il file dati_grafici/provenienza.json elenca percorsi e checksum degli input dell'esportatore.

G1–G7 mostrano i valori per replica e la media con deviazione standard campionaria (cinque repliche per condizione). G8–G9 riportano singole verifiche per modalità, senza barre statistiche.

## Figura 3.1 aggiornata

G1 comprende elaborazione, E2E e scomposizione del totale in elaborazione e residuo E2E. Il residuo è calcolato per run prima della media; comprende comunicazione e overhead applicativi, non la sola trasmissione. Le barre d'errore della composizione riguardano il totale E2E. La label del segmento remoto piccolo è posta sopra il bordo in nero.

Per generare solo G1, dalla cartella di questo script in MATLAB Online:

```matlab
genera_figura_task_a
```

Il PDF definitivo verificato è disponibile in [docs/figures/chapter_3](../../docs/figures/chapter_3/g3_01_A_tempi.pdf). Le esportazioni aggiuntive complete del generatore generale devono essere verificate dopo l'esecuzione in MATLAB Online; il nuovo PDF G1 è stato esportato dall'autore e controllato.
