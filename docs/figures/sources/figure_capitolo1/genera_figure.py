from reportlab.graphics.shapes import Drawing,Rect,Line,Polygon,String,Circle,PolyLine
from reportlab.graphics import renderPDF,renderSVG
from reportlab.lib.colors import HexColor,white
from pathlib import Path
import fitz
P=Path(__file__).parent
INK='#17344B';MUTED='#526576';BLUE='#246D8D';TEAL='#168473';ORANGE='#BB652B';BORDER='#D5DFE5';PALE='#F3F6F8'
def rect(d,x,y,w,h,fill=white,stroke=BORDER,r=14,sw=1.5):
 d.add(Rect(x,y,w,h,rx=r,ry=r,fillColor=HexColor(fill) if isinstance(fill,str) else fill,strokeColor=HexColor(stroke) if stroke else None,strokeWidth=sw))
def text(d,x,y,s,size=23,color=INK,bold=False,anchor='start'):
 d.add(String(x,y,s,fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,fillColor=HexColor(color),textAnchor=anchor))
def arrow(d,pts,color=BLUE,width=2.5):
 d.add(PolyLine([v for p in pts for v in p],strokeColor=HexColor(color),strokeWidth=width,fillColor=None))
 x,y=pts[-1];px,py=pts[-2];dx,dy=x-px,y-py;l=(dx*dx+dy*dy)**.5;ux,uy=dx/l,dy/l
 d.add(Polygon([x,y,x-ux*10-uy*4.5,y-uy*10+ux*4.5,x-ux*10+uy*4.5,y-uy*10-ux*4.5],fillColor=HexColor(color),strokeColor=None))
def label(d,x,y,s,color=BLUE,size=21):
 text(d,x,y,s,size,color,anchor='middle')
def base(k,title):
 d=Drawing(1100,570);rect(d,0,0,1100,570,white,None,0)
 rect(d,30,538,35,4,BLUE,None,2)
 text(d,80,532,k,15,MUTED,True)
 text(d,30,485,title,33,INK,True)
 return d

def chip(d,x,y,color=BLUE):
 rect(d,x,y,66,54,white,color,8,2)
 rect(d,x+16,y+14,34,26,'#EAF3F7',color,3,1.5)
 for v in [12,27,42]:
  for side in [0,66]:d.add(Line(x+side,y+v,x+side+(-8 if side==0 else 8),y+v,strokeColor=HexColor(color),strokeWidth=2))
 for v in [15,33,51]:
  d.add(Line(x+v,y-8,x+v,y,strokeColor=HexColor(color),strokeWidth=2));d.add(Line(x+v,y+54,x+v,y+62,strokeColor=HexColor(color),strokeWidth=2))
def server(d,x,y,color=BLUE):
 for j in range(3):
  rect(d,x,y+j*20,72,16,white,color,4,2)
  for i in range(2):d.add(Circle(x+10+9*i,y+j*20+8,1.8,fillColor=HexColor(color),strokeColor=None))
  d.add(Line(x+48,y+j*20+8,x+61,y+j*20+8,strokeColor=HexColor(color),strokeWidth=1.5))
def node(d,x,y,w,h,title,sub=None,color=BLUE):
 rect(d,x,y,w,h,white,color,10,1.7)
 text(d,x+w/2,y+h/2+(4 if sub else -7),title,23,INK,True,'middle')
 if sub:text(d,x+w/2,y+h/2-23,sub,18,MUTED,False,'middle')

def fig1():
 d=base('FUNZIONI LOCALI E CALCOLO ESTERNO','Distribuzione delle funzioni')
 rect(d,30,130,650,310,PALE,BORDER,18)
 rect(d,755,130,315,310,'#EFF6F8',BORDER,18)
 text(d,55,405,'Nodo embedded',27,INK,True)
 text(d,780,405,'Risorsa esterna',27,INK,True)
 node(d,50,255,120,68,'Sensori',color=BLUE)
 node(d,210,255,150,68,'Acquisizione',color=BLUE)
 node(d,400,255,120,68,'Controllo',color=BLUE)
 node(d,550,255,110,68,'Attuatori',color=BLUE)
 for a,b in [(170,210),(360,400),(520,550)]:arrow(d,[(a,289),(b,289)],BLUE,2)
 node(d,785,255,255,68,'Elaborazione','Task delegato',TEAL)
 arrow(d,[(285,323),(285,366),(912,366),(912,323)],TEAL)
 label(d,604,379,'Dati del task',TEAL)
 arrow(d,[(912,255),(912,187),(460,187),(460,255)],ORANGE)
 label(d,685,200,'Risultato',ORANGE)
 text(d,55,151,'Acquisizione e funzioni locali',20,MUTED)
 text(d,780,151,'Calcolo su un nodo esterno',20,MUTED)
 text(d,30,65,'La comunicazione affianca il flusso locale tra sensori e attuatori.',23,MUTED)
 return d

def fig2():
 d=base('COLLOCAZIONE DELLE RISORSE','Edge, Fog e Cloud Computing')
 xs=[30,395,760];colors=[BLUE,TEAL,ORANGE]
 for x,c in zip(xs,colors):
  rect(d,x,232,310,210,PALE,BORDER,16)
  rect(d,x+1,420,308,7,c,None,3)
 chip(d,152,351,BLUE)
 # Coordinated fog nodes.
 for x,y in [(505,359),(555,389),(585,350)]:rect(d,x,y,27,24,white,TEAL,4,2)
 for a,b in [((532,371),(555,401)),((569,389),(598,374)),((532,371),(585,362))]:d.add(Line(*a,*b,strokeColor=HexColor(TEAL),strokeWidth=1.7))
 server(d,880,350,ORANGE)
 for x,title,c in zip(xs,['EDGE','FOG','CLOUD'],colors):text(d,x+155,321,title,27,c,True,'middle')
 for x,lines in zip(xs,[['Calcolo vicino','alla sorgente dei dati'],['Risorse distribuite','e coordinate'],['Infrastruttura','computazionale condivisa']]):
  for i,line in enumerate(lines):text(d,x+155,285-i*27,line,22,INK,False,'middle')
 node(d,400,78,300,67,'Robot e sensori',color=INK)
 for x,c in zip([185,550,915],colors):
  if x==550:arrow(d,[(550,145),(550,232)],c)
  else:arrow(d,[(440 if x==185 else 660,145),(440 if x==185 else 660,183),(x,183),(x,232)],c)
 text(d,30,24,'Possibili collocazioni del calcolo; Edge e Fog possono sovrapporsi.',22,MUTED)
 return d

def formula(d,x,y,remote=False):
 text(d,x,y,'T',26,INK,True);text(d,x+16,y-6,'R' if remote else 'L',15,INK)
 if remote:
  text(d,x+38,y,'+',23,INK);text(d,x+65,y,'T',26,INK,True);text(d,x+81,y-6,'C',15,INK)

def fig3():
 d=base('POSIZIONE DI ESECUZIONE DEL TASK','Elaborazione locale e remota')
 rect(d,30,275,1040,175,PALE,BORDER,16)
 rect(d,30,65,1040,180,'#EFF6F8',BORDER,16)
 text(d,50,418,'LOCAL',21,BLUE,True);text(d,50,214,'REMOTE',21,TEAL,True)
 text(d,855,420,'Tempo complessivo',18,MUTED);formula(d,1000,392)
 text(d,855,220,'Tempo complessivo',18,MUTED);formula(d,950,193,True)
 node(d,75,327,210,64,'Client','Input e risultato',BLUE)
 node(d,580,327,245,64,'Nodo embedded','Esecuzione del task',BLUE)
 arrow(d,[(285,366),(580,366)],BLUE);label(d,432,380,'Richiesta',BLUE)
 arrow(d,[(702,327),(702,298),(180,298),(180,327)],ORANGE);label(d,432,307,'Risultato',ORANGE,19)
 node(d,75,119,210,64,'Client','Input e risultato',BLUE)
 node(d,435,119,210,64,'Nodo embedded','Proxy',TEAL)
 node(d,800,119,245,64,'Nodo remoto','Esecuzione del task',TEAL)
 arrow(d,[(285,160),(435,160)],BLUE);label(d,360,175,'Richiesta',BLUE,19)
 arrow(d,[(645,160),(800,160)],TEAL);label(d,722,175,'Inoltro',TEAL,19)
 arrow(d,[(922,119),(922,89),(540,89),(540,119)],ORANGE)
 arrow(d,[(525,119),(525,78),(180,78),(180,119)],ORANGE)
 # Separate return labels, clear of elbow routes.
 label(d,742,98,'Risultato',ORANGE,18);label(d,345,88,'Risposta',ORANGE,18)
 text(d,30,22,'T',22,INK,True);text(d,44,16,'C',13,INK)
 text(d,66,22,'comprende comunicazione e overhead applicativi.',22,MUTED)
 return d

for n,fn in enumerate([fig1,fig2,fig3],1):
 d=fn();basepath=P/f'fig_1_{n}'
 renderPDF.drawToFile(d,str(basepath.with_suffix('.pdf')))
 renderSVG.drawToFile(d,str(basepath.with_suffix('.svg')))
 with fitz.open(basepath.with_suffix('.pdf')) as doc:doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save(basepath.with_suffix('.png'))
print('Esportate tre figure PDF/SVG/PNG.')
