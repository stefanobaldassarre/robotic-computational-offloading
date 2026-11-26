from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'figure_capitolo1'))
# Import only drawing helpers, without running chapter 1 exports.
s=Path(__file__).resolve().parents[1]/'figure_capitolo1/genera_figure.py'
exec(s.read_text().split('for n,fn in enumerate')[0])
P=Path(__file__).parent

def base2(k,title,h=400):
 d=Drawing(1200,h);rect(d,0,0,1200,h,white,None,0)
 rect(d,25,h-26,32,4,BLUE,None,2);text(d,72,h-31,k,14,MUTED,True)
 text(d,25,h-76,title,29,INK,True)
 return d

def box(d,x,y,w,title,lines,color=BLUE,h=155):
 rect(d,x,y,w,h,PALE,BORDER,14);rect(d,x+1,y+h-7,w-2,5,color,None,2)
 text(d,x+18,y+h-39,title,25,color,True)
 for i,line in enumerate(lines):text(d,x+18,y+h-74-i*27,line,21,INK)

def f1():
 d=base2('ARCHITETTURA SPERIMENTALE','Tre nodi, due modalità di esecuzione')
 box(d,25,100,290,'Ubuntu',['Client di prova','Gazebo e controllo robot'])
 box(d,455,100,290,'Raspberry Pi 3 B+',['LOCAL: esegue il task','REMOTE: inoltra al Mac'],TEAL)
 box(d,885,100,290,'MacBook Air M3',['Esegue il task','nella modalità REMOTE'],TEAL)
 arrow(d,[(315,210),(455,210)],BLUE);label(d,385,225,'Input',BLUE,20)
 arrow(d,[(455,138),(315,138)],ORANGE);label(d,385,153,'Risultato',ORANGE,20)
 arrow(d,[(745,210),(885,210)],TEAL);label(d,815,225,'Input',TEAL,20)
 arrow(d,[(885,138),(745,138)],ORANGE);label(d,815,153,'Risultato',ORANGE,20)
 text(d,25,38,'Il collegamento Raspberry–Mac è utilizzato soltanto in REMOTE.',21,MUTED)
 return d

def f2():
 d=base2('COMPONENTI APPLICATIVE','Distribuzione dei servizi Docker')
 box(d,25,80,485,'Raspberry Pi',['LOCAL: container di elaborazione','REMOTE: container proxy'],BLUE,190)
 box(d,690,80,485,'MacBook Air M3',['REMOTE: container di elaborazione','Docker Desktop su macOS'],TEAL,190)
 text(d,45,103,'Un servizio e un proxy per ciascun task.',19,MUTED)
 text(d,710,103,'Container Linux nella VM di Docker Desktop.',19,MUTED)
 arrow(d,[(510,194),(690,194)],TEAL);label(d,600,210,'HTTP / LAN',TEAL,19)
 arrow(d,[(690,143),(510,143)],ORANGE);label(d,600,157,'JSON',ORANGE,19)
 text(d,25,30,'Modello Vosk montato in sola lettura nei container di riconoscimento.',21,MUTED)
 return d

def f3():
 d=base2('COMUNICAZIONE REQUEST–RESPONSE','Dalla richiesta al risultato remoto',450)
 xs=[170,600,1030]
 for x,t in zip(xs,['Ubuntu · client','Raspberry · proxy','Mac · servizio']):
  node(d,x-142,299,284,56,t,color=BLUE if x==170 else TEAL)
  d.add(Line(x,98,x,299,strokeColor=HexColor(BORDER),strokeWidth=2))
 arrow(d,[(170,263),(600,263)],BLUE);label(d,385,277,'POST /process + input',BLUE,19)
 arrow(d,[(600,218),(1030,218)],TEAL);label(d,815,232,'Inoltro del payload',TEAL,19)
 rect(d,1016,158,28,60,'#DCEFEA',TEAL,4);text(d,995,182,'Task',19,TEAL,False,'end')
 arrow(d,[(1030,144),(600,144)],ORANGE);label(d,815,158,'Risultato JSON',ORANGE,19)
 arrow(d,[(600,104),(170,104)],ORANGE);label(d,385,118,'Risposta JSON',ORANGE,19)
 text(d,25,55,'E2E: intervallo osservato su Ubuntu durante la chiamata HTTP.',21,INK)
 text(d,25,24,'Offload: intervallo di delega osservato sul Raspberry; elaborazione: algoritmo sul Mac.',20,MUTED)
 return d

def f4():
 d=base2('TASK E POSIZIONE DEL CALCOLO','Stessi input e algoritmi, diversa esecuzione',450)
 text(d,25,325,'TASK / INPUT',16,MUTED,True)
 text(d,350,325,'LOCAL · Raspberry',20,BLUE,True)
 text(d,760,325,'REMOTE · Raspberry → Mac',20,TEAL,True)
 rows=[('A · Immagine JPEG','OpenCV: quota di rosso','Azione e quota di rosso'),('B · Audio WAV','Vosk: riconoscimento','Lista ordinata di comandi'),('C · Mappa JSON','A*: pianificazione','Percorso e nodi espansi')]
 for i,(name,algo,out) in enumerate(rows):
  y=233-i*91
  rect(d,25,y,1150,78,PALE,BORDER,10)
  text(d,42,y+46,name,23,INK,True);text(d,42,y+18,out,18,MUTED)
  node(d,350,y+13,310,52,algo,color=BLUE)
  node(d,760,y+13,385,52,algo,color=TEAL)
 text(d,25,20,'In REMOTE il Raspberry fa da proxy; per C comprime il JSON con gzip sul collegamento al Mac.',20,MUTED)
 return d

def f5():
 d=base2('PROTOCOLLO OPERATIVO','Preparazione, misure e consolidamento',400)
 labels=[('1','Preparazione',['Input e modalità','Servizi pronti']),('2','Warm-up',['Richieste preliminari','escluse dalle misure']),('3','Acquisizione',['Richieste misurate','e verifica degli esiti']),('4','Consolidamento',['CSV e JSON','associati alla prova'])]
 for i,(n,t,lines) in enumerate(labels):
  x=25+i*300
  box(d,x,124,250,t,lines,BLUE if i<2 else TEAL,151)
  forunused=0
  if i<3:arrow(d,[(x+250,198),(x+300,198)],TEAL)
 rect(d,25,37,1150,62,'#EFF6F8',BORDER,10)
 text(d,45,74,'Campagne distinte',20,TEAL,True)
 text(d,45,49,'Tempi HTTP  •  CPU e memoria del Raspberry (riposo / attività)  •  Verifiche di movimento in Gazebo',20,INK)
 return d

for i,fn in enumerate([f1,f2,f3,f4,f5],1):
 d=fn();p=P/f'fig_2_{i}'
 renderPDF.drawToFile(d,str(p.with_suffix('.pdf')));renderSVG.drawToFile(d,str(p.with_suffix('.svg')))
 with fitz.open(p.with_suffix('.pdf')) as doc:doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save(p.with_suffix('.png'))
print('Cinque figure esportate.')
