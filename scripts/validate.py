#!/usr/bin/env python3
"""Validate a standalone checkout, including provenance hashes and word alignments."""
import collections, hashlib, html, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parents[1]
def path(name):
 p=(ROOT/name).resolve();assert p.is_relative_to(ROOT) and p.is_file(),('Unsafe or missing file',name);return p
def read(name):return json.loads(path(name).read_text())
def digest(raw):return hashlib.sha256(raw).hexdigest()
def leaves(x):
 if isinstance(x,str):yield x
 elif isinstance(x,(list,dict)):
  for v in (x.values() if isinstance(x,dict) else x):yield from leaves(v)
 else:raise AssertionError(('Invalid text node',type(x)))
def plain(t):
 t=re.sub(r'<sup class="footnote-marker">.*?</sup>\s*<i class="footnote">.*?</i>','',t,flags=re.S)
 return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',t))).strip()
m=read('manifest.json')
for name,expected in m['exported_sha256'].items():assert digest(path(name).read_bytes())==expected,('Checksum mismatch',name)
texts=read('catalog.json')['texts'];assert len({t['id'] for t in texts})==len(texts)
assert len(texts)==m['counts']['text_files']==265
byid={};images=0;footnotes=0;segments=0
for t in texts:
 d=read(t['file']);byid[t['id']]=d;strings=list(leaves(d['text']))
 assert t['text_language']=='de'
 if t['origin']=='Safran':assert t['source_manifest_entry']['kind']=='de' and (t['title'] in m['selection']['bible_books'] or t['title'].startswith(tuple(m['selection']['commentary_prefixes'])))
 else:assert t['origin']=='Sefaria' and t['title']=='Rashi on Genesis' and len(d['text'])==50
 assert t['license']==d.get('license')
 assert digest(json.dumps(d['text'],ensure_ascii=False,separators=(',',':')).encode())==t['textHash']
 assert len(strings)==t['segments'] and sum(bool(s.strip()) for s in strings)==t['nonempty_segments']
 count=sum(len(re.findall(r'<img\b[^>]*>',s,re.I)) for s in strings);assert count==t['embedded_images'];images+=count
 footnotes+=sum(s.count('class="footnote"') for s in strings);segments+=sum(bool(s.strip()) for s in strings)
 assert t['file'] in m['exported_sha256']
assert images==m['counts']['embedded_images']==507
assert footnotes==m['counts']['footnotes'] and segments==m['counts']['nonempty_segments']
series={'Zunz','Breuer','Philippson','Herxheimer','Goldschmidt','Hirsch','JuliusHirsch','Wolf','Mendelssohn'}
assert set(m['series'])==series
base={name:read(file) for name,file in m['base'].items()};nverses=ngroups=0
for a in m['alignments']:
 d=read(a['file']);assert d['series']==a['series'] and d['series'] in series
 tr=byid[d['translation_id']];he=base[d['book']]['words'];assert d['base_file']==m['base'][d['book']]
 assert len(d['verses'])==a['verses']
 groups_total=0
 for ref,groups in d['verses'].items():
  c,v=map(int,ref.split(':'));assert ref in he
  assert plain(' '.join(g[1] for g in groups))==plain(tr['text'][c-1][v-1]),(d['series'],d['book'],ref,'German text differs')
  for indexes,translation in groups:
   assert isinstance(translation,str) and all(type(i) is int and 1<=i<=len(he[ref]) for i in indexes),(d['book'],ref,'word index')
  groups_total+=len(groups)
 assert groups_total==a['groups'];nverses+=a['verses'];ngroups+=groups_total
assert len(m['alignments'])==m['counts']['alignment_files']==120
assert nverses==m['counts']['aligned_verses'] and ngroups==m['counts']['alignment_groups']
assert len(base)==m['counts']['base_books']==39
for field,key in [('references','reference_files'),('outlines','outline_files')]:
 assert len(m[field])==m['counts'][key]
 for name in m[field]:assert name in m['exported_sha256']
portraits=read('portraits/index.json');assert len({x['img'] for x in portraits})==m['counts']['portraits']
for x in portraits:assert 'portraits/'+x['img'] in m['exported_sha256']
assert {'Hertz on Exodus','Hertz on Numbers','Hertz on Deuteronomy','Rashi on Genesis'}<=set(t['title'] for t in texts)
for supplement in m['supplements']:
 assert digest(path(supplement['file']).read_bytes())==supplement['sha256']
 assert supplement['version_metadata']['actualLanguage']=='de'
assert m['editorial'] and all(f in m['exported_sha256'] for f in m['editorial'])
assert not any('/phono/' in f or '/buber/' in f for f in m['exported_sha256'])
print(json.dumps({'status':'ok','source_commit':m['source_commit'],'verified_files':len(m['exported_sha256']),'texts':len(texts),'embedded_images':images,'aligned_verses':nverses,'alignment_groups':ngroups},indent=2))
