from pathlib import Path as P
import re,csv,hashlib,io,html,zipfile
src=P(__file__).resolve().parent
out=src.parent
base='C3Atlas-Typology-Consolidation-v0.5'
pdf=base+'.pdf';bp=src/'baseline-0.4.pdf'
def rows(f):return list(csv.reader(f.open(encoding='utf-8-sig')))
def title(p):return p.read_text().splitlines()[0][2:]
legacy=[src/x for x in re.findall(r'\]\(([0-9][^()]+\.md)\)',(src/'index-0.4.md').read_text().split('## Assembly order')[1])]
new=sorted(src.glob('v5-*.md'))
assert len(legacy)==64 and len(new)==31
mods=new[:-1]+legacy+[new[-1]]
groups=[('Current findings and continuation',new),('Prior consolidations',legacy[:27]),('Parts I–XXV',legacy[27:52]),('Appendices A–L',legacy[52:])]
def anchor(t):return ''.join(x if x!=' ' else '-' for x in t.lower() if x.isalnum() or x in ' -_')
intro=f"""# C3Atlas Computational Capability Typology

**Research Consolidation Report 0.5 · 21 December 2026**

Through Part 12C.1c, Supplement A.10, Supplements B.1–B.8 and the Milestone 3 interim architecture review, including reflections on §22. Resume with [12C.1d](#appendix-m--continuation-brief). Sections 28–57 and Appendix M govern continuation. This is a cumulative research report. All assignments remain experimental.

[Report PDF]({pdf}) · [Modular sources](sources/) · [Coverage](sources/coverage-0.5.csv) · [Verification](sources/verification.md) · [Extended plan](sources/plan-0.5.md)

"""
read=intro+''.join('## '+g+'\n\n'+''.join(f'- [{title(p)}](#{anchor(title(p))})\n' for p in ps)+'\n' for g,ps in groups)
for p in mods:
 if p==legacy[0]:read+='\n---\n\n**Historical record through 0.4.** Earlier schedules and Appendix L are superseded. Return to [Appendix M](#appendix-m--continuation-brief) for the current plan.\n\n'
 if p==new[-1]:read+='\n---\n\n**Current plan · 0.5**\n\n'
 read+=p.read_text().strip()+'\n\n'
(out/'README.md').write_text(read)
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph,Table,TableStyle
from reportlab.lib.styles import ParagraphStyle
from pypdf import PdfReader,PdfWriter
from pypdf.generic import DecodedStreamObject,NameObject
from pypdf.annotations import Link
for k,f in [('A','Arial'),('B','Arial Bold'),('S','Georgia'),('H','Georgia Bold')]:
 fm.registerFont(TTFont(k,'/System/Library/Fonts/Supplemental/'+f+'.ttf'))
navy='#142E45';teal='#006D68';gray='#536879';pale='#E6F4F1';rule='#C9D9DC'
def txt(x,y,s,f='A',z=10,col=navy,right=False):
 c.setFillColor(C(col));c.setFont(f,z);(c.drawRightString if right else c.drawString)(x,y,s)
def box(x,y,w,h,col):
 c.setFillColor(C(col));c.rect(x,y,w,h,fill=1,stroke=0)
def furniture(n,hist=False):
 txt(48,757,'C3Atlas    /    COMPUTATIONAL CAPABILITY TYPOLOGY','B',9,teal)
 txt(564,757,'0.5     /     '+('HISTORICAL RECORD THROUGH 0.4' if hist else 'RESEARCH CONSOLIDATION'),'B',8,gray,True)
 for y in [746,47]:box(48,y,516,.65,rule)
 txt(48,30,'21 December 2026    /    '+('Earlier proposals and schedules     •     See Appendix M for next steps' if hist else 'Part 12C.1c    /    Interim architecture review'),'A',9,gray)
 txt(564,29,str(n),'B',10,teal,True)
def para(s,f,z,col=navy,ld=1.36):
 s=re.sub(r'\[([^]]+)\]\((https?://[^)]+)\)',r'<a href="\2" color="#006D68">\1</a>',html.escape(s,quote=False))
 return Paragraph(s,ParagraphStyle('b',fontName=f,fontSize=z,leading=z*ld,textColor=C(col)))
def layout(p,z,draw=False):
 y=724; t=title(p);key,t=t.split(' · ',1)
 if draw:txt(48,y,'CURRENT FINDINGS    /    '+key.upper() if key!='Appendix M' else 'APPENDIX M    /    NEXT INVESTIGATION','B',9,teal)
 y-=11;lines=[l for l in p.read_text().splitlines()[1:] if l];els=[(para(t,'H',21,ld=1.16),15)]
 while lines:
  l=lines.pop(0)
  if l.startswith('|'):
   a=[l];lines.pop(0)
   while lines and lines[0].startswith('|'):a.append(lines.pop(0))
   data=[[para(d.strip(),'B' if j==0 else 'A',z-.85,'#ffffff' if j==0 else navy,1.27) for d in line[1:-1].split('|')] for j,line in enumerate(a)]
   widths={6:[151]+[73]*5,8:[48,270]+[33]*6,4:[205,108,102,101],2:[174,342],3:[185,180,151],5:[105,91,91,126,103]}[len(data[0])]
   if key=="32":widths=[152]+[91]*4
   if key=="40":widths=[152]+[91]*4
   if key in ["53","54"]:widths=[68,135,313]
   if key=="52":widths=[104,412]
   tab=Table(data,colWidths=widths,style=TableStyle([('BACKGROUND',(0,0),(-1,0),C(teal)),('ROWBACKGROUNDS',(0,1),(-1,-1),[C('#edf4f5'),C('#f8fafb')]),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LINEBELOW',(0,1),(-1,-1),.4,C(rule))]))
   els.append((tab,12))
  elif l.startswith('## '):els.append((para(l[3:],'B',z+2,teal),5))
  elif l.startswith('> '):els.append((para(l[2:],'S',z+1,teal),14))
  elif re.match('W[0-9]',l):els.append((para(l,'A',z-.2),8))
  else:els.append((para(l,'A',z),9))
 for e,g in els:
  w,h=e.wrap(516,800);y-=h
  if draw:e.drawOn(c,48,y)
  y-=g
 return y
prior=PdfReader(bp)

nums=[prior.get_destination_page_number(a)+1 for a in prior.outline[1:]]
assert [a.title for a in prior.outline[1:]]==[title(p) for p in legacy]
contents=[('Findings and investigations',new[:17]),('Architecture and continuation',new[17:]),('Earlier investigations',legacy[:27]),('Cumulative investigations',legacy[27:52]),('Earlier appendices',legacy[52:])]
start=2+len(contents)
loc={p:i for i,p in enumerate(new,start)}
offset=start+len(new)-6
loc[new[-1]]=139+offset
loc.update({p:i+offset for p,i in zip(legacy,nums)})
buf=io.BytesIO()
c=Canvas(buf,pagesize=(612,792));links=[]
box(0,0,612,792,'#F5F9F8');box(0,432,612,360,navy);box(48,693,42,5,'#51CEB6')
txt(48,718,'C3Atlas','B',18,'#FFFFFF');txt(564,720,'RESEARCH CONSOLIDATION     /     0.5','B',10,'#B8E6DC',True)
txt(48,612,'Computational','H',39,'#FFFFFF');txt(48,560,'Capability Typology','H',39,'#FFFFFF')
txt(49,491,'Interim architecture review','S',19,'#BAE8DF')
txt(48,367,'PART 12C.1c     /     A.10 AND B.1–B.8     /     MILESTONE 3','B',11,teal)
for i,s in enumerate(['States, trajectories, sampling and simulation','One GCRT facet or independent qualifications?','Decisions, alternatives and the next investigation']):txt(48,317-i*30,s,'A',13)
box(48,148,516,1,rule);txt(48,120,'21 December 2026','B',11,teal);txt(48,92,'Cumulative research record   /   Typology under development','A',11,gray)
c.showPage()
for i,(label,ps) in enumerate(contents,2):
 furniture(i);txt(48,694,label,'H',21)
 txt(48,665,'Select a section to open it.    /    '+('Appendix M governs continuation.' if i<=3 else 'Earlier section numbers have been preserved.'),'A',10,gray)
 y=623
 for p in ps:
  a,b=title(p).split(' · ',1);size=min(10.5,412/fm.stringWidth(b,'A',1));txt(48,y,a,'B',9,teal);txt(119,y,b,'A',size);txt(562,y,str(loc[p]),'B',10,teal,True);box(48,y-6,516,.45,rule);links.append((i,loc[p],y))
  y-=min(29,550/len(ps))
 c.showPage()
for p in new:
 furniture(loc[p]); z=12
 while layout(p,z)<52:z-=.1
 print(p.name[:8],round(z,1),int(layout(p,z,True)));c.showPage()

for i in range(5,139):
 box(0,746,612,46,'#ffffff');box(0,0,612,48,'#ffffff')
 furniture(i+offset,True);c.showPage()
c.save()
gen=PdfReader(buf);w=PdfWriter()
for p in gen.pages[:start+len(new)-2]:w.add_page(p)
for i in range(5,139):
 p=prior.pages[i-1]
 d=p.get_contents().get_data()
 if i<=21 or i==138:
  m=d.find(b'\nq\n');assert 0<m<1050
  d=d[d.rfind(b'0 .427451 .407843 rg',0,m):]
 else:
  m=d.rfind(b'q\n0.0 0.0 612 792 re');assert m>0
  d=d[:m]
 stream=DecodedStreamObject();stream.set_data(d);p[NameObject('/Contents')]=stream
 p.merge_page(gen.pages[i+offset])
 w.add_page(p)
assert len(w.pages)==loc[legacy[-1]]
w.add_page(gen.pages[start+len(new)-2])
for i,j,y in links:w.add_annotation(i-1,Link(rect=(47,y-5,565,y+13),target_page_index=j-1))
w.add_outline_item('Contents',1)
for p in mods:w.add_outline_item(title(p),loc[p]-1)
w.add_metadata({'/Title':'C3Atlas Computational Capability Typology | Consolidation 0.5','/Subject':'Cumulative research through Milestone 3, 21 December 2026'})
w.write(out/pdf)
