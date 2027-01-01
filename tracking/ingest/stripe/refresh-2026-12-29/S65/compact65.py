from pathlib import Path
import hashlib
def compact(left,right,paired):
 lines=paired.splitlines()[2:]; bodies=[]; old=[]; new=[]; size=0; prior=None
 key='@L'
 for row in lines:
  a,s=row.split(' ',1)
  x,y=a.split('|'); assert not s.startswith(key)
  kind=x!='-',y!='-';assert any(kind)
  if kind!=prior or size>=22:
   bodies.append(key+a)
   size=0
  prior=kind;size+=1
  bodies.append(s)
  if kind[0]:
   old.append(s);assert int(x)==len(old)
  if kind[1]:
   new.append(s);assert int(y)==len(new)
 header='\nComplete captures, 2026-11-07 left | 2026-12-29 right. Each @Lold|new header gives the exact starting line numbers of the following verbatim block. Dash means absent on that side. Increment both present numbers per line including blanks until the next @L. Both numbers present means the entire block occurs identically on both sides. No lines omitted. Use exact current numbers for short quotes. Prefer quoting a nonblank first line immediately under a header whose right-hand number is known.\n'
 out=header+'\n'.join(bodies)+'\n'
 rebuilt=[[],[]]; count=0
 for line in out.split('\n')[2:-1]:
  if line.startswith(key):
   points=line[len(key):].split('|');assert len(points)==2
   for i,v in enumerate(points):
    if v!='-':assert int(v)==len(rebuilt[i])+1
   count+=1
  else:
   for i,v in enumerate(points):
    if v!='-':rebuilt[i].append(line)
 def digest(x):return hashlib.sha256(x).hexdigest()
 report=dict(blocks=count,chars=len(out),bytes=len(out.encode()),sha256=digest(out.encode()),original=digest(paired.encode()))
 for p,ls,second,name in zip([left,right],[old,new],rebuilt,['previous','current']):
  buf=Path(p).read_bytes()
  assert ls==second
  raw=('\n'.join(second)+('\n' if buf.endswith(b'\n')else '')).encode()
  assert raw==buf
  report[name]=dict(path=str(p),bytes=len(buf),lines=len(ls),sha256=digest(raw),final_newline=buf.endswith(b'\n'))
 return out,report

def h(f):
 return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def text(f):
 return Path(f).read_text()
def ensure(value,scope):
 if not value:raise ValueError(scope)
def paired(r):
 import difflib
 before=r['prior_raw'];after=r['raw_path'];ensure(h(before)==r['prior_sha256'] and h(after)==r['raw_sha256'],'paired drift')
 a=text(before).splitlines();b=text(after).splitlines();z=[];va=[];vb=[]
 for op,x,y,u,v in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if op=='equal':
   for i,j in zip(range(x,y),range(u,v)):
    ensure(a[i]==b[j],'pair');z.append(f'{i+1}|{j+1} {b[j]}');va.append(a[i]);vb.append(b[j])
  else:
   for i in range(x,y):z.append(f'{i+1}|- {a[i]}');va.append(a[i])
   for j in range(u,v):z.append(f'-|{j+1} {b[j]}');vb.append(b[j])
 ensure(va==a and vb==b,'pair integrity')
 return '\nBoth full captures in order, one row per line. Columns are '+r.get('prior_fetched',before[-13:-3])+' line | 2026-12-29 line then original content. Read both columns in full, including identical lines. A dash means absent on that side, two line numbers mean the same verbatim line occurs in BOTH. The right-hand column is the CURRENT line number. The trusted order is authoritative. The coordinator reconstructed and verified every line on each side independently.\n'+ '\n'.join(z)+'\n'

def verify(job,proof):
 original=paired(job)
 shorter,report=compact(job['prior_raw'],job['raw_path'],original)
 ensure(report==proof,'S3301 lossless reconstruction')
 return len(original)-len(shorter)
