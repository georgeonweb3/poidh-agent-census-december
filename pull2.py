import urllib.request,json,time,os,concurrent.futures
BASE="https://indexer.poidh.xyz/api/v1"
def get(args):
 name,off=args
 for i in range(5):
  try:
   req=urllib.request.Request(f"{BASE}/{name}?limit=100&offset={off}",headers={'User-Agent':'Mozilla/5.0'})
   return name,off,json.load(urllib.request.urlopen(req,timeout=40))
  except Exception as e: time.sleep(2+i*2)
 return name,off,None
# estimate totals: bounties done, claims ~12500, tx ~19000, participations ?, votes ?, users ?
jobs=[]
for name,total in [('claims',13000),('transactions',20000),('participations',8000),('votes',3000),('users',8000),('leaderboard',8000)]:
 for off in range(0,total,100): jobs.append((name,off))
res={}
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
 for name,off,page in ex.map(get,jobs):
  if page: res.setdefault(name,[]).extend(page)
  print(name,off,len(page) if page else 0,flush=True)
for name,rows in res.items():
 # dedupe by id/address+chain
 seen={}; 
 for r in rows: seen[json.dumps(r,sort_keys=True)[:200]]=r
 rows=list(seen.values())
 json.dump(rows,open(os.path.expanduser(f'~/workspace/scratch/poidh-1619/data/{name}.json'),'w'))
 print(name,'TOTAL',len(rows))
