#!/usr/bin/env python3
"""Export public German texts/commentaries and nine German interlinear series."""
import hashlib,html,json,pathlib,re,subprocess,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
REPO=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '../Safran').resolve()
APP=REPO/'app' if (REPO/'app/bundled/manifest.json').exists() else REPO
GIT=pathlib.Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],cwd=REPO,text=True).strip())
tracked=set(subprocess.check_output(['git','ls-files','-z'],cwd=GIT).decode().split('\0'))
previous=json.loads((ROOT/'manifest.json').read_text()) if (ROOT/'manifest.json').exists() else {}
inputs={};outputs={}
def digest(raw):return hashlib.sha256(raw).hexdigest()
def read(name):
 p=APP/name;rel=p.relative_to(GIT).as_posix();assert rel in tracked,('Untracked/private input rejected',rel)
 raw=p.read_bytes();inputs[rel]=digest(raw);return raw
def write(name,raw):
 p=ROOT/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw);outputs[name]=digest(raw)
def copy(source,target):raw=read(source);write(target,raw);return raw
def dump(name,data):write(name,(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n').encode())
def leaves(value):
 if isinstance(value,str):yield value
 elif isinstance(value,list):
  for v in value:yield from leaves(v)
 elif isinstance(value,dict):
  for v in value.values():yield from leaves(v)
 else:raise TypeError(type(value))
def text_hash(d):return digest(json.dumps(d['text'],ensure_ascii=False,separators=(',',':')).encode())
def plain(t):
 t=re.sub(r'<sup class="footnote-marker">.*?</sup><i class="footnote">.*?</i>','',t)
 return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',t)).strip()
source=json.loads(read('bundled/manifest.json'))
bible_books=set(json.loads((ROOT/'manifest.json').read_text())['base'])
commentary_prefixes=('Philippson on ','Herxheimer on ','Breuer on ','Hirsch on ','Rav Hirsch on ','David Zvi Hoffmann on ','Wolf on ','Dawidowicz on ','Hertz on ','Rashi on ')
items=[i for i in source['items'] if i.get('kind')=='de' and (i['title'] in bible_books or i['title'].startswith(commentary_prefixes))]
assert len({i['rel'] for i in items})==len(items)
catalog=[];docs={};titles=set()
for item in sorted(items,key=lambda i:(i['title'],i['versionTitle'],i['rel'])):
 file='texts/'+item['rel'].removeprefix('own/');raw=copy('bundled/'+item['rel'],file);d=json.loads(raw);strings=list(leaves(d['text']));identifier=digest(item['rel'].encode())[:16]
 record={'origin':'Safran','id':identifier,'title':d['title'],'versionTitle':d['versionTitle'],'file':file,'source':'bundled/'+item['rel'],'text_language':'de','source_language_field':d.get('language'),'license':d.get('license'),'source_manifest_entry':item,'textHash':text_hash(d),'segments':len(strings),'nonempty_segments':sum(bool(s.strip()) for s in strings),'footnotes':sum(s.count('class="footnote"') for s in strings),'embedded_images':sum(len(re.findall(r'<img\b[^>]*>',s,re.I)) for s in strings)}
 catalog.append(record);docs[identifier]=d;titles.add(item['title'])
# Explicitly requested Sefaria supplement, independently hashed and identified.
supplement=json.loads((ROOT/'sources/sefaria/manifest.json').read_text())
suppraw=(ROOT/supplement['file']).read_bytes();assert digest(suppraw)==supplement['sha256']
supp=json.loads(suppraw);assert supp['title']=='Rashi on Genesis' and len(supp['text'])==50
assert supplement['version_metadata']['actualLanguage']=='de'
file='texts/Rashi on Genesis/de/'+supp['versionTitle']+'.json';write(file,suppraw)
write(supplement['file'],suppraw);write('sources/sefaria/manifest.json',(ROOT/'sources/sefaria/manifest.json').read_bytes())
strings=list(leaves(supp['text']));identifier=digest(supplement['url'].encode())[:16]
catalog.append({'origin':'Sefaria','id':identifier,'title':supp['title'],'versionTitle':supp['versionTitle'],'file':file,'source':supplement['file'],'text_language':'de','source_language_field':supp.get('language'),'license':supp.get('license'),'source_manifest_entry':None,'textHash':text_hash(supp),'segments':len(strings),'nonempty_segments':sum(bool(s.strip()) for s in strings),'footnotes':sum(s.count('class="footnote"') for s in strings),'embedded_images':sum(len(re.findall(r'<img\b[^>]*>',s,re.I)) for s in strings)})
docs[identifier]=supp;titles.add(supp['title'])
# The only interlinear series exported here are public German translations.
series=['Zunz','Breuer','Philippson','Herxheimer','Goldschmidt','Hirsch','JuliusHirsch','Wolf','Mendelssohn']
raw=read('interlin-sources.js').decode();sources=json.loads(raw.rsplit('})(',1)[1].strip().removesuffix(';').removesuffix(')'))
assert set(sources)==set(series)|{'Umschrift'}
alignments=[];base={}
for p in sorted((APP/'interlin').glob('*.js')):
 if p.name=='index.js':continue
 raw=read('interlin/'+p.name).decode();part=json.loads(raw.split(']=',1)[1].strip().removesuffix(';'));book=p.stem.replace('_',' ')
 assert set(part)<=set(series)|{'Umschrift'}
 he_items=[i for i in source['items'] if i['title']==book and i.get('kind')=='he' and i['versionTitle'].startswith('Westminster')];assert len(he_items)==1
 he_raw=read('bundled/'+he_items[0]['rel']);he=json.loads(he_raw);words={}
 for c,ch in enumerate(he['text'],1):
  for v,t in enumerate(ch,1):words[f'{c}:{v}']=[html.unescape(re.sub(r'<[^>]+>','',w)) for w in re.findall(r'<span class="w"[^>]*>(.*?)</span>',t)]
 basefile='base/'+p.stem+'.json';dump(basefile,{'book':book,'source_metadata':{k:v for k,v in he.items() if k!='text'},'source_sha256':digest(he_raw),'textHash':text_hash(he),'words':words});base[book]=basefile
 for name in series:
  if name not in part:continue
  info=sources[name][book]
  match=[r for r in catalog if r['title']==book and r['versionTitle']==info['translation']['versionTitle'] and r['textHash']==info['translation']['textHash']];assert len(match)==1,(name,book,'Translation source mismatch')
  r=match[0];d=docs[r['id']];assert info['he']['textHash']==text_hash(he)
  for ref,groups in part[name].items():
   c,v=map(int,ref.split(':'));assert plain(' '.join(g[1] for g in groups))==plain(d['text'][c-1][v-1]),(name,book,ref,'Text reconstruction')
   assert all(isinstance(i,int) and 1<=i<=len(words[ref]) for group in groups for i in group[0]),(name,book,ref,'Invalid source word index')
  file='interlinear/'+name+'/'+p.stem+'.json';dump(file,{'series':name,'book':book,'translation_id':r['id'],'base_file':basefile,'source_metadata':info,'verses':part[name]});alignments.append({'series':name,'book':book,'file':file,'translation_id':r['id'],'verses':len(part[name]),'groups':sum(len(v) for v in part[name].values())})
# Include existing references/outlines for works represented in the German catalog.
reference_files=[];outline_files=[]
for p in sorted((APP/'bundled/links').glob('*.tsv')):
 if any(p.stem==t or p.stem.startswith(t+', ') for t in titles):
  file='references/'+p.name;copy('bundled/links/'+p.name,file);reference_files.append(file)
for p in sorted((APP/'outlines').glob('*.json')):
 outline=json.loads(p.read_text())
 if p.stem in titles or outline.get('book') in titles:
  file='outlines/'+p.name;copy('outlines/'+p.name,file);outline_files.append(file)
# Archive public editorial source work, keeping scripts in their original layout.
for rel in sorted(tracked):
 prefix=(APP/'tools/interlinear').relative_to(GIT).as_posix()+'/'
 if not rel.startswith(prefix):continue
 suffix=rel[len(prefix):]
 if suffix.startswith(('phono/','buber/')) or '__pycache__' in suffix:continue
 copy('tools/interlinear/'+suffix,'source-tools/interlinear/'+suffix)
# Preserve the completed corpus audit, corrections and explicit review decisions.
editorial_files=[]
for rel in sorted(tracked):
 prefix=(APP/'tools/editorial').relative_to(GIT).as_posix()+'/'
 if not rel.startswith(prefix):continue
 suffix=rel[len(prefix):]
 if '__pycache__' in suffix:continue
 target='editorial/'+suffix
 copy('tools/editorial/'+suffix,target);editorial_files.append(target)
for name in ['SOURCES.md','SOURCES.de.md']:
 if (APP/name).exists():copy(name,'docs/upstream/'+name)
# Portraits selected from public entries whose matching text occurs in an edition title.
portrait_text=read('portraits/index.js').decode();script="const fs=require('fs'),vm=require('vm'),box={window:{}};vm.runInNewContext(fs.readFileSync(process.argv[1],'utf8'),box,{timeout:10000});process.stdout.write(JSON.stringify(box.window.PORTRAITS));"
portraits=json.loads(subprocess.check_output(['node','-e',script,str(APP/'portraits/index.js')],text=True));selected=[p for p in portraits if any(p['match'].casefold() in r['versionTitle'].casefold() for r in catalog)]
for image in sorted({p['img'] for p in selected}):copy('portraits/'+image,'portraits/'+image)
dump('portraits/index.json',selected)
dump('catalog.json',{'scope':'Public German Bible translations and Bible commentaries from the pinned Safran manifest, plus the explicitly requested German Sefaria edition of Rashi on Genesis','texts':catalog})
commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=GIT,text=True).strip()
assert not subprocess.check_output(['git','diff','HEAD','--name-only','--',*inputs],cwd=GIT,text=True).strip(),'Commit changed source inputs before exporting'
manifest={'source_repository':'https://github.com/mitkin89/Safran','source_commit':commit,'source_subdirectory':APP.relative_to(GIT).as_posix(),'counts':{'text_files':len(catalog),'edition_titles':len({r['versionTitle'] for r in catalog}),'work_titles':len(titles),'nonempty_segments':sum(r['nonempty_segments'] for r in catalog),'footnotes':sum(r['footnotes'] for r in catalog),'alignment_files':len(alignments),'aligned_verses':sum(a['verses'] for a in alignments),'alignment_groups':sum(a['groups'] for a in alignments),'base_books':len(base),'reference_files':len(reference_files),'outline_files':len(outline_files),'portraits':len({p['img'] for p in selected})},'series':{n:{'books':sum(a['series']==n for a in alignments),'verses':sum(a['verses'] for a in alignments if a['series']==n)} for n in series},'alignments':alignments,'base':base,'references':reference_files,'outlines':outline_files,'source_sha256':inputs,'exported_sha256':outputs}
manifest['editorial']=editorial_files
manifest['supplements']=[supplement]
manifest['selection']={'scope':'German Bible translations, Bible commentaries and German interlinear alignments','bible_books':sorted(bible_books),'commentary_prefixes':list(commentary_prefixes),'explicit_supplement':'Rashi on Genesis (Bamberger, edited by Igor Itkin)'}
manifest['counts']['embedded_images']=sum(r['embedded_images'] for r in catalog)
for stale,expected in previous.get('exported_sha256',{}).items():
 if stale not in outputs:
  p=ROOT/stale
  assert p.resolve().is_relative_to(ROOT)
  if p.exists():
   assert digest(p.read_bytes())==expected,('Modified stale export requires review',stale)
   p.unlink()
(ROOT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(manifest['counts'],indent=2))
