import json, urllib.request as h, urllib.parse as p, xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
queries={
'arxiv':('https://export.arxiv.org/api/query',dict(search_query='(ti:Behrend OR ti:"progression-free" OR ti:"arithmetic progressions" OR ti:"cap sets" OR ti:"reducible sets") AND submittedDate:[202611010000 TO 202612172359]',max_results=300,sortBy='submittedDate',sortOrder='descending')),
'datacite':('https://api.datacite.org/dois',{'query':'titles.title:(Behrend OR "progression-free" OR "arithmetic progressions" OR "reducible sets") AND created:[2026-11-27 TO 2026-12-18]','page[size]':250}),
'zenodo':('https://zenodo.org/api/records',dict(q='(title:Behrend OR title:"progression-free" OR title:"arithmetic progressions" OR title:"reducible sets") AND created:[2026-11-27 TO 2026-12-18]',size=100)),
'openalex':('https://api.openalex.org/works',{'filter':'from_publication_date:2026-11-25,title.search:Behrend|progression-free|arithmetic progressions|reducible sets','per_page':200})}
def run(k):
 url,params=queries[k]
 try:
  data=h.urlopen(h.Request(url+'?'+p.urlencode(params),headers={'User-Agent':'LiteratureReview/1.0'}),timeout=35).read()
  if k=='arxiv':
   root=ET.fromstring(data)
   rows=[(e.findtext('{*}id'),e.findtext('{*}title')) for e in root.findall('{*}entry')]
  else:
   j=json.loads(data)
   if k=='datacite':rows=[(v['id'],v['attributes']['titles'][0]['title']) for v in j['data']]
   if k=='zenodo':rows=[(str(v['id']),v['metadata']['title']) for v in j['hits']['hits']]
   if k=='openalex':rows=[(v['id'],v['title']) for v in j['results']]
  print(k,len(rows),flush=True)
  open(k+'.txt','w').write('\n'.join(x+' '+' '.join(y.split()) for x,y in rows)+'\n')
 except Exception as e:print(k,str(e))
with ThreadPoolExecutor(4) as pool:list(pool.map(run,queries))
