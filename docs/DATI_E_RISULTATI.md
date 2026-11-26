# Dati e risultati riproducibili

Tutte le run selezionate e analizzate nella tesi sono già presenti nella repository: nessuna nuova campagna è stata aggiunta con l'analisi della variabilità.

| Task | CSV temporali | Richieste misurate | Blocchi CPU/RAM |
|---|---:|---:|---:|
| A | 10 | 1.000 | 10 |
| B | 10 | 450 | 10 |
| C | 10 | 5.000 | 50 |
| Totale | 30 | 6.450 | 70 |

LOCAL usa run 611–615, REMOTE 711–715 in ogni task. Gli ID non identificano prove comuni tra task. I CSV B conservano tre righe warm-up per file; le 450 misure escludono questi warm-up. C contiene cento richieste per ciascuno dei cinque livelli in ogni run.

I 70 blocchi CPU/RAM comprendono 8.150 richieste misurate e i file originali lato Ubuntu/Raspberry. Gli indici task_*/resources/runs.json definiscono la selezione. Il termine resource_pilot nei nomi è storico: questi sono i blocchi della campagna risorse documentata. Controllare gli indici per i file CSV/JSON associati.

- [Inventario per file con checksum](../analysis/data_inventory.csv)
- [Grafici e anteprime](figures/README.md)
- [Dati derivati e procedura MATLAB](../analysis/grafici/README.md)
- [Variabilità tra run](../analysis/run_variability/README.md)
- [Risorse A](../task_a/resources/README.md), [B](../task_b/resources/README.md), [C](../task_c/resources/README.md)
- [Verifiche movimento B](../task_b/functional_checks/README.md), [C L1](../task_c/functional_checks/README.md)

I risultati funzionali sono evidenze circoscritte, non nuove repliche dei benchmark. Input, mappe, manifest e dataset disponibili restano nelle cartelle dei task con la loro provenienza. Non sono inclusi modelli esterni scaricabili o immagini Docker esportate. Per gli audio sintetici e le dipendenze si applicano le condizioni richiamate in MATERIALI_DI_TERZI.md.

Le prove tecniche fallite, le run incomplete e i pilot preliminari esclusi non sono introdotti in questo aggiornamento. L'inventario è completo rispetto ai dati selezionati nella tesi, non a ogni tentativo effettuato durante lo sviluppo. Ulteriori tentativi richiederebbero file originali e motivazioni di esclusione.

I dati originali non sono modificati. Elaborazioni statistiche e grafici sono derivati riproducibili e mantengono distinta la campagna temporale dalla campagna risorse. Una bassa variabilità tra cinque run non esclude effetti sistematici, non implica equivalenza statistica e non rende universali i risultati.
