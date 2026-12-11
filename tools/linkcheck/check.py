import requests, concurrent.futures as cf, csv, sys, time
from urllib.parse import urljoin
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
H={'User-Agent':UA,'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','Accept-Language':'en-GB,en;q=0.9'}
def one(u):
    chain=[];cur=u
    try:
        for _ in range(10):
            r=requests.get(cur,headers=H,allow_redirects=False,timeout=25,stream=True)
            r.close()
            chain.append(str(r.status_code))
            if r.status_code in (301,302,303,307,308) and r.headers.get('Location'):
                cur=urljoin(cur,r.headers['Location']); continue
            return [u,chain[0],r.status_code,cur,'>'.join(chain)]
        return [u,chain[0],'LOOP',cur,'>'.join(chain)]
    except Exception as e:
        return [u,chain[0] if chain else 'ERR','ERR:'+type(e).__name__,cur,'>'.join(chain)]
urls=[l.strip() for l in open('tools/linkcheck/urls.txt') if l.strip()]
with cf.ThreadPoolExecutor(16) as ex: res=list(ex.map(one,urls))
with open('tools/linkcheck/out.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t'); w.writerow(['url','first','final','final_url','chain']); w.writerows(res)
print('done',len(res))
