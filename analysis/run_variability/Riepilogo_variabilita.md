# Variabilità tra le cinque run

Fonte: medie ricalcolate dai 6.450 campioni temporali definitivi. Warm-up esclusi. Run LOCAL 611–615 e REMOTE 711–715. Per B: una condizione per numero di comandi; per C: una condizione per livello. Ogni media di run pesa allo stesso modo.

SD: deviazione standard campionaria delle cinque medie. CV: SD/media × 100. Minimo e massimo sono medie di run, non singole richieste. Analisi descrittiva, senza test di significatività o equivalenza.

| Task | Condizione | Modalità | Media E2E (ms) | SD (ms) | Min–max (ms) | CV (%) |
|---|---|---|---:|---:|---:|---:|
| A | all | local | 39.674 | 0.536 | 39.189–40.485 | 1.351 |
| A | all | remote | 40.111 | 0.321 | 39.637–40.509 | 0.801 |
| B | 1 | local | 2591.107 | 6.968 | 2581.625–2597.692 | 0.269 |
| B | 1 | remote | 218.943 | 1.395 | 217.589–221.250 | 0.637 |
| B | 3 | local | 5054.016 | 15.711 | 5029.577–5070.970 | 0.311 |
| B | 3 | remote | 382.578 | 2.021 | 380.071–384.654 | 0.528 |
| B | 5 | local | 7522.430 | 31.895 | 7491.822–7571.436 | 0.424 |
| B | 5 | remote | 541.714 | 2.147 | 538.742–544.661 | 0.396 |
| C | L1 | local | 68.700 | 0.267 | 68.359–69.091 | 0.388 |
| C | L1 | remote | 106.927 | 0.459 | 106.425–107.375 | 0.429 |
| C | L2 | local | 89.896 | 0.483 | 89.093–90.257 | 0.537 |
| C | L2 | remote | 109.980 | 0.447 | 109.721–110.773 | 0.406 |
| C | L3 | local | 153.714 | 0.411 | 153.475–154.447 | 0.267 |
| C | L3 | remote | 117.635 | 0.530 | 116.944–118.313 | 0.450 |
| C | L4 | local | 294.193 | 1.084 | 292.362–295.252 | 0.368 |
| C | L4 | remote | 131.003 | 0.732 | 130.305–132.115 | 0.559 |
| C | L5 | local | 432.011 | 0.401 | 431.545–432.490 | 0.093 |
| C | L5 | remote | 138.049 | 0.796 | 136.968–139.202 | 0.577 |

## Lettura dei risultati

La dispersione delle medie E2E è contenuta nelle run osservate: il CV è inferiore all’1,4% per tutte le condizioni. Questo descrive la ripetibilità nel protocollo eseguito; non esclude effetti sistematici dovuti all’ordine delle prove o alle condizioni comuni.

Per A la differenza delle medie REMOTE–LOCAL è circa 0,437 ms, confrontabile con le SD tra run (0,536 ms LOCAL e 0,321 ms REMOTE). Gli intervalli min–max si sovrappongono. Non si può affermare equivalenza o superiorità temporale dalla sola vicinanza delle medie.

Per B e C gli intervalli min–max osservati delle medie LOCAL e REMOTE non si sovrappongono in nessuna condizione. B favorisce REMOTE in tutte le lunghezze; C favorisce LOCAL a L1–L2 e REMOTE a L3–L5. È una constatazione descrittiva sui dati disponibili, non un test inferenziale.

Le cinque run mostrano stabilità ma non sono state dimensionate qui mediante analisi di potenza. Aumentare le repliche può migliorare la precisione; non rimuove automaticamente limiti di protocollo o generalizzazione. I dati delle risorse appartengono a una campagna distinta e non sono inclusi in questa sintesi E2E.

Il CSV comprende anche le statistiche del solo processing. Lo script permette di riprodurre il calcolo dalle medie per replica incluse.
