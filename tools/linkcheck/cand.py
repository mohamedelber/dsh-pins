import requests, concurrent.futures as cf, csv
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
H={'User-Agent':UA,'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','Accept-Language':'en-GB,en;q=0.9'}
def one(row):
    u,ph=row
    try:
        r=requests.get(u,headers=H,timeout=30)
        t=r.text if 'pdf' not in r.headers.get('Content-Type','') else ''
        hit='' if not ph else ('yes' if ph.lower() in t.lower() else 'no')
        title=''
        if '<title' in t.lower():
            i=t.lower().find('<title'); j=t.find('>',i); k=t.lower().find('</title>',j)
            title=' '.join(t[j+1:k].split())[:120]
        return [u,r.status_code,r.url,hit,r.headers.get('Content-Type',''),title]
    except Exception as e:
        return [u,'ERR:'+type(e).__name__,'','','','']
rows=[l.rstrip('\n').split('\t') for l in open('tools/linkcheck/cand.tsv') if l.strip()]
rows=[(r[0],r[1] if len(r)>1 else '') for r in rows]
with cf.ThreadPoolExecutor(12) as ex: res=list(ex.map(one,rows))
with open('tools/linkcheck/cand_out.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t'); w.writerow(['url','status','final','phrase','type','title']); w.writerows(res)
