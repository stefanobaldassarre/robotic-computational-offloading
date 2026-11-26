"""Rigenera SHA256SUMS dalla radice del progetto, senza modificare i dati."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parents[1]
with (root/'SHA256SUMS').open('w',encoding='utf-8',newline='\n') as out:
 for p in sorted(root.rglob('*')):
  if p.is_file() and not any(x in {'.git','__pycache__','.venv','venv','.pytest_cache'} for x in p.relative_to(root).parts) and p.name!='SHA256SUMS' and p.suffix!='.pyc':
   out.write(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n')
print('SHA256SUMS aggiornato.')
