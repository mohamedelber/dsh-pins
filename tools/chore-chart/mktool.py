import json
exec(open('charts.py').read())
HINT={"ages-3-5":"Ages 3 to 5, stars","ages-6-8":"Ages 6 to 8","ages-9-12":"Ages 9 to 12, points","teens":"Ages 13 and up","family":"Who does what","blank":"Your own chores"}
LAB={"ages-3-5":"Little Helpers","ages-6-8":"Weekly chart","ages-9-12":"Points chart","teens":"Teen chart","family":"Family chart","blank":"Blank chart"}
out=[]
for d in DESIGNS:
    out.append(dict(key=d['key'],label=LAB[d['key']],hint=HINT[d['key']],title=d['title'],sub=d['sub'].replace('  ',' '),mark=d['mark'],points=bool(d.get('points')),family=bool(d.get('family')),split=d.get('split') or 0,theme=list(d['theme']),rows=[r[0] if r else "" for r in d['rows']]))
js=json.dumps(out,ensure_ascii=False)
assert "'" not in js and '&' not in js, js
t=open('tool_src.html').read()
t=t.replace('<h3>Make your chore chart</h3>','<h3>Customize your chore chart, then print it</h3>')
t=t.replace('<p class="sub">Pick a chart, type a name, then tap a box each time a chore is done. Your checks stay saved on this device. Print it or save it as a PDF any time.</p>','<p class="sub">Pick a chart, choose a color, a fun theme and a frame, type a name and change any chore, then print it or save it as a PDF. No sign-up. You can also tap the boxes to check off chores on screen; your checks stay saved on this device.</p>')
t=t.replace('__DESIGNS__',js)
for bad in ['&','</script','<!--']:
    pass
s=t[t.find('<script>'):]
assert '&' not in s and ']]>' not in s
open('tool.html','w').write(t)
print(len(t.encode()))
