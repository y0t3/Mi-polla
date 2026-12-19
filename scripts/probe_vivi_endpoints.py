import re, urllib.request
from html.parser import HTMLParser
URLS=[
 "https://vivitusuerte.com/assets/comun.js?v=12-009s",
 "https://vivitusuerte.com/pizarra/ciudad",
]
def get(url):
 req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 Chrome/125','Cache-Control':'no-cache'})
 with urllib.request.urlopen(req,timeout=20) as r:
  print("STATUS",url,r.status,r.headers.get("Access-Control-Allow-Origin"),r.headers.get("Content-Type"))
  return r.read().decode("utf-8","replace")
js=get(URLS[0]); print("JS_SIZE",len(js))
for needle in ("api/juegos","pizarra","fecha","datepicker","$.get","$.ajax","ajax","data-pizarra","momento","Nocturna"):
 pts=[m.start() for m in re.finditer(re.escape(needle),js,re.I)]
 print("JS_KEY",needle,len(pts))
 for p in pts[:18]:
  print("  SNIP",re.sub(r"\s+"," ",js[max(p-210,0):p+310])[:520])
html=get(URLS[1]);print("HTML_SIZE",len(html))
p=html.find('data-pizarra-momento="4"')
print("NOCT_TABLE_HTML",re.sub(r"\s+"," ",html[p:p+3700])[:3700])
print("HTML_BOTTOM",re.sub(r"\s+"," ",html[-2300:]))

import json, urllib.error
for d in ('2026-12-16','2026-12-17','2026-12-18'):
 url='https://vivitusuerte.com/api/juegos/pizarras?fecha='+d+'&url=ciudad'
 print('\nPRIZE_API_DATE',d)
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 Chrome/125','Referer':'https://vivitusuerte.com/pizarra/ciudad','Accept':'application/json'})
  with urllib.request.urlopen(req,timeout=18) as r:
   body=r.read().decode('utf8','replace')
   print('HTTP',r.status,'CT',r.headers.get('Content-Type'),'CORS',r.headers.get('Access-Control-Allow-Origin'),'LENGTH',len(body))
   j=json.loads(body)
   print('API_KEYS',list(j) if isinstance(j,dict) else type(j).__name__,'ERR',j.get('error') if isinstance(j,dict) else None)
   if isinstance(j,dict):
    z=j.get('datos',{});print('DATA_IDS',list(z) if isinstance(z,dict) else type(z).__name__)
    if isinstance(z,dict):
     for k,v in z.items():
      if k=='4' or 'momento_4' in str(k):print('NIGHT',k,str(v)[:2000])
    print('RAW_SAMPLE',str(j)[:2400])
 except urllib.error.HTTPError as e:
  print('HTTP_ERROR',e.code,e.read().decode('utf8','replace')[:1100])
 except Exception as e:
  print('ERR',repr(e))
for needle in ('function apiSecurityEnabled','function asegurarTokenApi','function apiHeaders','function popularPizarras'):
 p=js.find(needle);print('AUTH_JS',needle,'AT',p,'SNIP',re.sub(r'\s+',' ',js[p:p+1000]))
