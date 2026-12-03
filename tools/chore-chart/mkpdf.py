import json, math, sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
exec(open('charts.py').read())
ICON = {k: chr(int(v, 16)) for k, v in json.load(open('icons.json')).items()}
for n in ['Mont-R', 'Mont-B', 'Lora-R', 'Lora-B']:
    pdfmetrics.registerFont(TTFont(n, f'f/{n}.ttf'))
pdfmetrics.registerFont(TTFont('FA', 'f/fa-solid-900.ttf'))
INK = HexColor('#342E2A'); MUT = HexColor('#6E645C'); BG = HexColor('#F7F1E9'); BD = HexColor('#E3D7C8'); WHITE = HexColor('#FFFFFF')
CLEAR = Color(1, 1, 1, alpha=0)


def star(c, cx, cy, r, stroke, fill=None):
    p = c.beginPath()
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close()
    c.setStrokeColor(stroke); c.setLineWidth(1.4); c.setLineJoin(1)
    if fill: c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill else 0)


def field(c, name, x, y, w, h, size=11):
    c.acroForm.textfield(name=name, x=x, y=y - 3, width=w, height=h + 6, borderWidth=0, borderColor=None,
                         fillColor=None, textColor=INK, fontName='Helvetica', fontSize=size, forceBorder=False, tooltip='Tap to type')


def chart(c, d, W, H, tag):
    M = 34
    acc, light, dark = [HexColor(x) for x in d['theme']]
    # header
    c.setFillColor(BG); c.rect(0, H - 92, W, 92, stroke=0, fill=1)
    c.setFillColor(acc); c.rect(0, H - 92, W, 4, stroke=0, fill=1)
    c.setFillColor(acc); c.setFont('Mont-B', 8.5); c.drawString(M, H - 30, 'FREE PRINTABLE CHORE CHART')
    c.setFillColor(INK); c.setFont('Lora-B', 26); c.drawString(M, H - 60, d['title'])
    c.setFillColor(MUT); c.setFont('Mont-R', 10); c.drawString(M, H - 79, d['sub'])
    # name + week fields
    nx = W - M - 250
    c.setFillColor(INK); c.setFont('Mont-B', 11); c.drawString(nx, H - 50, 'Family' if d.get('family') else 'Name')
    c.setStrokeColor(MUT); c.setLineWidth(.8); c.line(nx + 42, H - 52, W - M, H - 52)
    field(c, f'{tag}_name', nx + 44, H - 51, 250 - 46, 16, 13)
    c.drawString(nx, H - 76, 'Week of')
    c.line(nx + 58, H - 78, W - M, H - 78)
    field(c, f'{tag}_week', nx + 60, H - 77, 250 - 62, 16, 11)
    # table geometry
    pts = d.get('points'); fam = d.get('family')
    top = H - 108; bottom = 74
    lw = 300 if not fam else 230
    ww = 70 if fam else 0
    pw = 56 if pts else 0
    dw = (W - 2 * M - lw - ww - pw) / 7
    rows = d['rows']; split = d.get('split')
    nsec = 2 if split else 0
    hh = 26
    rh = min(66 if d['mark'] == 'star' else 52, (top - bottom - hh - nsec * 18) / len(rows))
    x0 = M
    # header row
    c.setFillColor(acc); c.roundRect(x0, top - hh, W - 2 * M, hh, 7, stroke=0, fill=1)
    c.setFillColor(WHITE); c.setFont('Mont-B', 11)
    c.drawString(x0 + 14, top - 17.5, 'Chore')
    if fam: c.drawCentredString(x0 + lw + ww / 2, top - 17.5, 'Who')
    for i, dd in enumerate(DAYS):
        c.drawCentredString(x0 + lw + ww + dw * i + dw / 2, top - 17.5, dd)
    if pts: c.drawCentredString(W - M - pw / 2, top - 17.5, 'Points')
    y = top - hh - 6
    for i, r in enumerate(rows):
        if split and i in (0, split):
            c.setFillColor(dark); c.setFont('Mont-B', 9.5)
            c.drawString(x0 + 4, y - 12, 'EVERY DAY' if i == 0 else 'ONCE A WEEK  ·  check the day you did it')
            y -= 18
        if i % 2 == 0:
            c.setFillColor(light); c.roundRect(x0, y - rh, W - 2 * M, rh, 6, stroke=0, fill=1)
        cy = y - rh / 2
        if r:
            label, ic = r
            ir = min(22 if d['mark'] == 'star' else 15, rh * 0.36)
            c.setFillColor(WHITE); c.setStrokeColor(acc); c.setLineWidth(1.2); c.circle(x0 + 12 + ir, cy, ir, stroke=1, fill=1)
            c.setFillColor(dark); fs = ir * 1.05; c.setFont('FA', fs)
            c.drawCentredString(x0 + 12 + ir, cy - fs * 0.36, ICON[ic])
            c.setFillColor(INK); c.setFont('Mont-R', 13 if d['mark'] == 'star' else (11.5 if rh > 34 else 10.5))
            c.drawString(x0 + 24 + 2 * ir, cy - 4, label)
        else:
            c.setStrokeColor(BD); c.setLineWidth(.8); c.line(x0 + 12, cy - 9, x0 + lw - 10, cy - 9)
            field(c, f'{tag}_chore{i}', x0 + 12, cy - 8, lw - 24, 18, 11)
            if fam:
                c.line(x0 + lw + 6, cy - 9, x0 + lw + ww - 6, cy - 9)
                field(c, f'{tag}_who{i}', x0 + lw + 6, cy - 8, ww - 12, 18, 10)
        for k in range(7):
            cx = x0 + lw + ww + dw * k + dw / 2
            if d['mark'] == 'star':
                star(c, cx, cy, min(21, rh * 0.36), acc, WHITE)
            else:
                s = min(20, rh * 0.5)
                c.setFillColor(WHITE); c.setStrokeColor(acc); c.setLineWidth(1.2)
                c.roundRect(cx - s / 2, cy - s / 2, s, s, 4, stroke=1, fill=1)
        if pts:
            c.setStrokeColor(BD); c.line(W - M - pw + 10, cy - 9, W - M - 10, cy - 9)
            field(c, f'{tag}_pts{i}', W - M - pw + 10, cy - 8, pw - 20, 18, 11)
        y -= rh
    # footer: reward box
    c.setStrokeColor(BD); c.setFillColor(HexColor('#FFFDF9')); c.setLineWidth(1)
    bw = W - 2 * M - (150 if pts else 0)
    c.roundRect(M, 26, bw, 38, 8, stroke=1, fill=1)
    c.setFillColor(acc); c.setFont('FA', 13); c.drawString(M + 12, 40, ICON['gift'])
    c.setFillColor(INK); c.setFont('Mont-B', 11); c.drawString(M + 32, 40, 'My reward this week:')
    c.setStrokeColor(BD); c.line(M + 160, 38, M + bw - 12, 38)
    field(c, f'{tag}_reward', M + 162, 39, bw - 176, 17, 11)
    if pts:
        c.setFillColor(HexColor('#FFFDF9')); c.roundRect(W - M - 140, 26, 140, 38, 8, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont('Mont-B', 11); c.drawString(W - M - 128, 40, 'Total points')
        c.line(W - M - 50, 38, W - M - 12, 38)
        field(c, f'{tag}_total', W - M - 50, 39, 38, 17, 11)
    c.setFillColor(MUT); c.setFont('Mont-R', 7.5)
    c.drawString(M, 13, 'dailyspacehacks.com  ·  Free for personal and classroom use')
    c.drawRightString(W - M, 13, 'Icons: Font Awesome Free (CC BY 4.0)')
    c.showPage()


def build(designs, size, out, label):
    W, H = landscape(size)
    c = canvas.Canvas(out, pagesize=(W, H))
    c.setTitle('Free Printable Chore Chart - ' + label); c.setAuthor('Daily Space Hacks'); c.setSubject('dailyspacehacks.com')
    for d in designs:
        chart(c, d, W, H, d['key'].replace('-', ''))
    c.save()


if __name__ == '__main__':
    import os
    os.makedirs('pdf', exist_ok=True)
    for sz, nm in [(letter, 'letter'), (A4, 'a4')]:
        build(DESIGNS, sz, f'pdf/chore-charts-all-6-{nm}.pdf', 'All 6 Designs')
        for d in DESIGNS:
            build([d], sz, f"pdf/chore-chart-{d['key']}-{nm}.pdf", d['title'])
    print(sorted(os.listdir('pdf')))
