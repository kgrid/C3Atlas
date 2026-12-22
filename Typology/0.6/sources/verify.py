"""Run after build.py. Also checks the manifest when supplied."""
import hashlib,csv,re
from pathlib import Path as P
from pypdf import PdfReader
import pypdfium2 as pdfium
s=P(__file__).resolve().parent
p=s.parent/'C3Atlas-Typology-Consolidation-v0.6.pdf'
if (s/'SHA256SUMS').exists():
 lines=(s/'SHA256SUMS').read_text().splitlines()
 for row in lines:
  h,n=row.split('  ',1);assert hashlib.sha256((s/n).read_bytes()).hexdigest()==h,n
 assert {x.name for x in s.iterdir() if x.is_file() and x.name!='SHA256SUMS' and not x.name.startswith('.')}=={r.split('  ',1)[1] for r in lines}
for f in s.glob('*.csv'):
 a=list(csv.reader(f.open(encoding='utf-8-sig')));assert all(len(x)==len(a[0]) for x in a),f
doc=PdfReader(p);b=(s.parent/'README.md').read_text()
assert len(doc.pages)==214 and len(doc.outline)==137
dest=[doc.get_destination_page_number(x) for x in doc.outline[1:]]
ids={page.indirect_reference.idnum:i for i,page in enumerate(doc.pages)}
links=[ids[a.get_object()['/Dest'][0].idnum] for page in doc.pages[1:8] for a in page['/Annots']]
assert sorted(links)==sorted(dest)
urls=[a.get_object()['/A']['/URI'] for page in doc.pages[43:48] for a in page['/Annots']]
assert set(urls)=={x['URL'] for x in csv.DictReader((s/'sources-0.6.csv').open())}
for f in list(s.glob('v[56]-*.md'))+list(s.glob('[0-9][0-9]-*.md')):
 assert f.read_text().strip() in b,f
for a in doc.outline[1:]:
 assert '- ['+a.title+'](#' in b,a.title
assert len(list(csv.DictReader((s/'competency-0.6.csv').open())))==33
assert b.rstrip().endswith('Repository work, publication and formal adoption require separate direction.')
def renders(path):
 pdf=pdfium.PdfDocument(str(path))
 for page in pdf:
  im=page.render(scale=.5).to_pil().convert('RGB')
  assert len(set(im.get_flattened_data()))>3
  yield im.crop((0,24,306,371)).tobytes()
a=list(renders(p));h=list(renders(s/'C3Atlas-Typology-Consolidation-v0.5.pdf'))
diff=[i for i in range(165) if a[48+i]!=h[6+i]]
print('Historical render differences:',diff)
assert not diff
print('214 pages, 136 sections, 136 internal links, 54 source targets, all CSV widths and historical body images verified.')
