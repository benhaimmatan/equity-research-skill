#!/usr/bin/env python3
"""Minimal dependency-free Markdown-to-text PDF renderer for the deliverable."""
from pathlib import Path
import re, textwrap
src=Path('NetApp_NTAP_Equity_Research_Report_2026-08-16.md')
out=Path('NetApp_NTAP_Equity_Research_Report_2026-08-16.pdf')
s=src.read_text()
s=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',s)
s=s.replace('**','').replace('`','').replace('### ','').replace('## ','').replace('# ','')
repl={'–':'-','—':'-','≥':'>=','≤':'<=','×':'x','≈':'~','▼':'v','…':'...','’':"'",'“':'"','”':'"','→':'->','−':'-','▓':'#','│':'|','─':'-','\u00a0':' '}
for a,b in repl.items(): s=s.replace(a,b)
lines=[]
for raw in s.splitlines():
 raw=raw.strip()
 if not raw: lines.append(''); continue
 if raw.startswith('|'):
  raw=' | '.join(c.strip() for c in raw.strip('|').split('|'))
  if set(raw.replace('|','').replace(' ','')) <= {'-',':'}: continue
 prefix='* ' if raw.startswith('- ') else ''
 if prefix: raw=raw[2:]
 lines.extend(textwrap.wrap(prefix+raw,width=105,break_long_words=False,replace_whitespace=False) or [''])
# paginate
per=54; pages=[lines[i:i+per] for i in range(0,len(lines),per)]
objs=[]
def obj(data): objs.append(data); return len(objs)
font=obj(b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>')
page_ids=[]; content_ids=[]
# reserve pages tree id later by placing placeholder
pages_id=obj(b'')
for pi,page in enumerate(pages,1):
 y=760; commands=['BT','/F1 8 Tf','10 TL']
 for line in page:
  safe=line.encode('cp1252','replace').decode('cp1252').replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
  commands.append(f'1 0 0 1 42 {y} Tm ({safe}) Tj'); y-=13
 commands.append(f'1 0 0 1 280 28 Tm (Page {pi} of {len(pages)}) Tj'); commands.append('ET')
 stream='\n'.join(commands).encode('cp1252')
 cid=obj(b'<< /Length '+str(len(stream)).encode()+b' >>\nstream\n'+stream+b'\nendstream'); content_ids.append(cid)
 pid=obj(b''); page_ids.append(pid)
for pid,cid in zip(page_ids,content_ids):
 objs[pid-1]=f'<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 {font} 0 R >> >> /Contents {cid} 0 R >>'.encode()
objs[pages_id-1]=f'<< /Type /Pages /Kids [{" ".join(f"{p} 0 R" for p in page_ids)}] /Count {len(page_ids)} >>'.encode()
catalog=obj(f'<< /Type /Catalog /Pages {pages_id} 0 R >>'.encode())
pdf=bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n'); offsets=[0]
for i,data in enumerate(objs,1):
 offsets.append(len(pdf)); pdf.extend(f'{i} 0 obj\n'.encode()+data+b'\nendobj\n')
xref=len(pdf); pdf.extend(f'xref\n0 {len(objs)+1}\n'.encode()); pdf.extend(b'0000000000 65535 f \n')
for off in offsets[1:]: pdf.extend(f'{off:010d} 00000 n \n'.encode())
pdf.extend(f'trailer\n<< /Size {len(objs)+1} /Root {catalog} 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode())
out.write_bytes(pdf)
print(f'{out}: {len(pages)} pages, {len(pdf)} bytes')
