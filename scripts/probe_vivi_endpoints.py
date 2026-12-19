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
