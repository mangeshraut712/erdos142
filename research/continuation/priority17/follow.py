from concurrent.futures import ThreadPoolExecutor
import urllib.request as h, json,urllib.parse as p
def parse(id):
 url='https://api.datacite.org/dois/10.5281/zenodo.'+id
 try:
  a=json.load(h.urlopen(url,timeout=20))['data']['attributes']
  open('doi'+id+'.txt','w').write(a['titles'][0]['title']+'\n'+str(a['creators'][0]['name'])+'\n'+'\n'.join(z['description'] for z in a['descriptions']))
 except Exception as e:print(id,str(e))
with ThreadPoolExecutor(4) as pool:list(pool.map(parse,['25295448','25276688','24898979','25120776','25120448','25120436','25165957','25313299']))
for tag,url in [('zenodosmall','https://zenodo.org/api/records?'+p.urlencode({'q':'title:Behrend','size':20,'sort':'mostrecent'})),('citing','https://api.openalex.org/works?filter=cites:W7242024473')]:
 try:
  d=json.load(h.urlopen(url,timeout=22))
  v=[(str(x['id']),x['metadata']['title']) for x in d['hits']['hits']] if tag=='zenodosmall' else [(x['id'],x['title']) for x in d['results']]
  open(tag+'.txt','w').write('\n'.join(str(x) for x in v)+'\n')
  print(tag,len(v))
 except Exception as e: print(tag,str(e))
