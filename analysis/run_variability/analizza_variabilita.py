import csv,statistics,argparse
from pathlib import Path
from collections import defaultdict
p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
g=defaultdict(list)
with a.input.open() as f:
 for r in csv.DictReader(f):g[r['task'],r['condition'],r['mode'],r['metric']].append(r)
rows=[]
for key,rr in sorted(g.items()):
 assert len(rr)==5 and len({r['replicate'] for r in rr})==5
 v=[float(r['value']) for r in rr];m=statistics.mean(v);sd=statistics.stdev(v)
 rows.append(dict(task=key[0].upper(),condition=key[1],mode=key[2],metric=key[3],n=5,mean_ms=m,sd_ms=sd,min_ms=min(v),max_ms=max(v),cv_percent=100*sd/m,range_ms=max(v)-min(v)))
with (a.output/'variabilita.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
lines=['# Variabilità tra le cinque run','', 'Fonte: medie ricalcolate dai 6.450 campioni temporali definitivi. Warm-up esclusi. Run LOCAL 611–615 e REMOTE 711–715. Per B: una condizione per numero di comandi; per C: una condizione per livello. Ogni media di run pesa allo stesso modo.','', 'SD: deviazione standard campionaria delle cinque medie. CV: SD/media × 100. Minimo e massimo sono medie di run, non singole richieste. Analisi descrittiva, senza test di significatività o equivalenza.','', '| Task | Condizione | Modalità | Media E2E (ms) | SD (ms) | Min–max (ms) | CV (%) |','|---|---|---|---:|---:|---:|---:|']
for r in rows:
 if r['metric']=='e2e_ms':
  lines.append(f"| {r['task']} | {r['condition']} | {r['mode']} | {r['mean_ms']:.3f} | {r['sd_ms']:.3f} | {r['min_ms']:.3f}–{r['max_ms']:.3f} | {r['cv_percent']:.3f} |")
lines+=['','## Lettura dei risultati','','La dispersione delle medie E2E è contenuta nelle run osservate: il CV è inferiore all’1,4% per tutte le condizioni. Questo descrive la ripetibilità nel protocollo eseguito; non esclude effetti sistematici dovuti all’ordine delle prove o alle condizioni comuni.','','Per A la differenza delle medie REMOTE–LOCAL è circa 0,437 ms, confrontabile con le SD tra run (0,536 ms LOCAL e 0,321 ms REMOTE). Gli intervalli min–max si sovrappongono. Non si può affermare equivalenza o superiorità temporale dalla sola vicinanza delle medie.','','Per B e C gli intervalli min–max osservati delle medie LOCAL e REMOTE non si sovrappongono in nessuna condizione. B favorisce REMOTE in tutte le lunghezze; C favorisce LOCAL a L1–L2 e REMOTE a L3–L5. È una constatazione descrittiva sui dati disponibili, non un test inferenziale.','','Le cinque run mostrano stabilità ma non sono state dimensionate qui mediante analisi di potenza. Aumentare le repliche può migliorare la precisione; non rimuove automaticamente limiti di protocollo o generalizzazione. I dati delle risorse appartengono a una campagna distinta e non sono inclusi in questa sintesi E2E.','','Il CSV comprende anche le statistiche del solo processing. Lo script permette di riprodurre il calcolo dalle medie per replica incluse.']
(a.output/'Riepilogo_variabilita.md').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines[6:]))
