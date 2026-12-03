#!/usr/bin/env python3
"""Mockups av tre utseenden för Handbollssviten: startsida, PracticePlanner-översikt och Tracker-vy."""
import base64, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = HERE + '/node_modules/@fontsource/'

def face(name, fam, ws):
    out = ''
    for w in ws:
        b = base64.b64encode(open(f'{R}{fam}/files/{fam}-latin-{w}-normal.woff2', 'rb').read()).decode()
        out += f"@font-face{{font-family:'{name}';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}\n"
    return out
FONTS = face('Outfit', 'outfit', [400, 500, 600, 700]) + face('Instrument Sans', 'instrument-sans', [400, 700])

APPS = [
    ('Tracker', 'Följ målvaktens räddningar och skott match för match.', ''),
    ('Teambuilder', 'Bygg trupper och lag för träning och cuper.', ''),
    ('Playbook', 'Rita spelmönster och spela upp dem steg för steg.', 'Beta'),
    ('PracticePlanner', 'Planera träningspasset med tider, övningar och upplägg.', 'Beta'),
    ('Matchanalys', 'Se vad laget behöver träna på utifrån matchrapporterna.', 'Under utveckling'),
]
MATERIAL = [
    ('Målvaktskompendium', 'Målvaktsträning för unga målvakter.'),
    ('Grunder och skott', 'Fånga, passa och skjuta i fart. För utespelare 9–14 år.'),
    ('Korskörning', 'Utespelare och målvakter tränar tillsammans.'),
    ('Manualer', 'Guider för alla apparna som PDF.'),
]

THEMES = {
 'A': dict(name='A – Hallkväll', vars='''--bg:#0d0e0b;--panel:#161812;--line:#2b2e25;--text:#efeadd;--muted:#8d9082;--acc:#ff5b2e;--acc2:#a9c98a;--onacc:#0d0e0b;'''),
 'B': dict(name='B – Taktiktavla', vars='''--bg:#f1eee4;--panel:#faf8f1;--line:#12161b;--text:#12161b;--muted:#5c6168;--acc:#1f3fd0;--acc2:#ffd400;--onacc:#ffffff;'''),
 'D': dict(name='A på papper', vars='''--bg:#f1eee4;--panel:#faf8f1;--line:rgba(18,22,27,.2);--text:#12161b;--muted:#5c6168;--acc:#f0501a;--acc2:#5f8f3e;--onacc:#12161b;'''),
 'C': dict(name='C – Redaktionell', vars='''--bg:#f6f6ee;--panel:#ffffff;--line:#111111;--text:#111111;--muted:#5f625a;--acc:#111111;--acc2:#e2f58a;--onacc:#ffffff;'''),
}

BASE = '''
*{box-sizing:border-box}
html{-webkit-font-smoothing:antialiased}
body{margin:0;background:var(--bg);color:var(--text);font:400 15px/1.5 'Instrument Sans',sans-serif}
h1,h2,h3,.o{font-family:'Outfit',sans-serif;margin:0}
a{color:inherit;text-decoration:none}
.app{display:grid;grid-template-columns:232px 1fr;min-height:100vh}
.side{padding:28px 22px;display:flex;flex-direction:column;gap:4px}
.side .brand{font:600 20px 'Outfit';margin-bottom:2px}
.side .sub{font:700 10px 'Instrument Sans';letter-spacing:.18em;text-transform:uppercase;margin-bottom:26px}
.side a{padding:8px 0;font-size:15px}
.side .grow{flex:1}
.side .foot{font-size:12px}
main{position:relative;overflow:hidden}
.kick{font:700 11px 'Instrument Sans';letter-spacing:.16em;text-transform:uppercase}
.tag{display:inline-block;font:700 10px 'Instrument Sans';letter-spacing:.12em;text-transform:uppercase;margin-left:10px;vertical-align:middle}
svg.court{position:absolute;pointer-events:none}
'''

A = '''
.side{border-right:1px solid var(--line)}
.side .sub{color:var(--muted)}
.side a{color:var(--muted)}
.side a.on{color:var(--text)}
.side a.on::before{content:"";display:inline-block;width:7px;height:7px;background:var(--acc);margin-right:10px}
.side a:not(.on){padding-left:17px}
.side .foot{color:var(--muted)}
main{padding:44px 52px}
.kick{color:var(--acc)}
h1{font:600 60px/1 'Outfit';letter-spacing:-.025em;margin:6px 0 12px}
.lead{color:var(--muted);max-width:560px;margin:0 0 32px}
.nums{display:flex;margin-bottom:36px;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.nums div{flex:1;padding:18px 0 16px 20px;border-left:1px solid var(--line)}
.nums div:first-child{border-left:0;padding-left:0}
.nums b{display:block;font:500 56px/1 'Outfit';letter-spacing:-.02em}
.nums span{color:var(--muted);font-size:13px}
h2.sec{font:700 11px 'Instrument Sans';letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin:0 0 10px}
.next{margin-bottom:34px}
.next .n{display:grid;grid-template-columns:18px 1fr auto auto;gap:14px;align-items:baseline;padding:13px 0;border-top:1px solid var(--line)}
.next .n:last-child{border-bottom:1px solid var(--line)}
.next .n b{font:500 22px 'Outfit'}
.next .n span{color:var(--muted)}
.dot{width:8px;height:8px;background:var(--line);display:inline-block}
.dot.p{background:var(--acc2)}.dot.s{background:var(--acc)}
.next .n em{font-style:normal;font-size:13px;color:var(--muted)}
.wk{display:grid;grid-template-columns:104px 1fr;padding:11px 0;border-top:1px solid var(--line);align-items:start}
.wk .w{font:600 15px 'Outfit'}.wk .w small{display:block;font:400 12px 'Instrument Sans';color:var(--muted)}
.ds{display:flex;gap:10px;flex-wrap:wrap}
.d{padding:5px 14px 5px 11px;border-left:3px solid var(--line);font-size:13px;color:var(--muted)}
.d b{display:block;color:var(--text);font:500 15px 'Outfit'}
.d.p{border-color:var(--acc2)}.d.s{border-color:var(--acc)}
svg.court{right:-60px;top:-30px;width:520px;opacity:.4}
.big{font:500 120px/0.95 'Outfit';letter-spacing:-.04em}
.stat-l{color:var(--muted)}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;width:100%}
.cell{aspect-ratio:1.5;display:flex;flex-direction:column;justify-content:flex-end;padding:10px 12px;font:500 30px 'Outfit';color:var(--text);position:relative}
.cell small{font:400 11px 'Instrument Sans';color:var(--muted);letter-spacing:.04em}
.mrow{display:grid;grid-template-columns:1fr auto auto;gap:18px;padding:12px 0;border-top:1px solid var(--line);align-items:baseline}
.mrow b{font:500 18px 'Outfit'}.mrow span{color:var(--muted)}.mrow em{font:500 18px 'Outfit';font-style:normal}
'''

B = '''
.side{background:var(--text);color:var(--bg)}
.side .sub{color:#9aa0a8}
.side a{color:#c9ccd1}
.side a.on{color:#fff;box-shadow:inset 3px 0 0 var(--acc2);padding-left:12px;background:rgba(255,255,255,.06)}
.side a:not(.on){padding-left:15px}
.side .foot{color:#9aa0a8}
main{padding:0 0 40px}
.pad{padding:34px 48px 0}
.top{border-top:6px solid var(--text);border-bottom:1px solid var(--line);padding:18px 48px 18px;display:flex;align-items:baseline;gap:22px;background:var(--panel)}
.top .kick{color:var(--acc)}
h1{font:700 48px/1 'Outfit';letter-spacing:-.02em}
.lead{color:var(--muted);max-width:560px;margin:10px 0 26px}
.nums{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--line);margin-bottom:30px;background:var(--panel)}
.nums div{padding:14px 16px;border-left:1px solid var(--line)}
.nums div:first-child{border-left:0}
.nums b{display:block;font:700 46px/1 'Outfit';color:var(--acc)}
.nums span{font-size:13px;color:var(--muted)}
h2.sec{font:700 12px 'Instrument Sans';letter-spacing:.14em;text-transform:uppercase;margin:0 0 10px}
.next{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:30px}
.next .n{border:1px solid var(--line);background:var(--panel);padding:12px 14px;display:flex;flex-direction:column;gap:2px;position:relative}
.next .n:first-child{background:var(--acc2)}
.next .n .dot{display:none}
.next .n b{font:600 20px 'Outfit'}
.next .n span{font-size:13px;color:var(--muted)}.next .n:first-child span{color:#3a3300}
.next .n em{font-style:normal;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin-top:6px}
.wk{display:grid;grid-template-columns:104px 1fr;border-top:1px solid rgba(18,22,27,.25);padding:9px 0}
.wk .w{font:700 14px 'Outfit'}.wk .w small{display:block;font:400 12px 'Instrument Sans';color:var(--muted)}
.ds{display:flex;gap:8px;flex-wrap:wrap}
.d{border:1px solid var(--line);background:var(--panel);padding:4px 12px;font-size:12.5px;color:var(--muted)}
.d b{display:block;color:var(--text);font:600 14px 'Outfit'}
.d.p{background:var(--acc);color:#cfd6ff;border-color:var(--acc)}.d.p b{color:#fff}
.d.s{background:var(--acc2)}.d.s{color:#3a3300}
svg.court{display:none}
.big{font:700 112px/0.95 'Outfit';letter-spacing:-.04em;color:var(--acc)}
.stat-l{color:var(--muted)}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid var(--line);background:var(--panel)}
.cell{aspect-ratio:1.5;display:flex;flex-direction:column;justify-content:flex-end;padding:8px 10px;font:700 28px 'Outfit';color:var(--text);position:relative;border:1px solid rgba(18,22,27,.25)}
.cell small{font:400 11px 'Instrument Sans';color:var(--muted)}
.mrow{display:grid;grid-template-columns:1fr auto auto;gap:18px;padding:10px 14px;border:1px solid var(--line);margin-bottom:8px;background:var(--panel);align-items:baseline}
.mrow b{font:600 17px 'Outfit'}.mrow span{color:var(--muted)}.mrow em{font:700 17px 'Outfit';font-style:normal;color:var(--acc)}
'''

C = '''
.side{background:var(--acc2);color:#111;border-right:2px solid #111}
.side .sub{color:#3d4420}
.side a{color:#111}
.side a.on{font-weight:700;border-bottom:2px solid #111;align-self:flex-start;padding:8px 0 4px}
.side .foot{color:#3d4420}
main{padding:44px 56px;background:var(--bg)}
.kick{color:#111;background:var(--acc2);padding:3px 8px;display:inline-block}
h1{font:700 64px/1 'Outfit';letter-spacing:-.03em;margin:12px 0 10px}
.lead{color:var(--muted);max-width:540px;margin:0 0 34px}
.nums{display:flex;gap:44px;margin-bottom:34px;border-top:2px solid #111;padding-top:14px}
.nums b{display:block;font:700 128px/0.9 'Outfit';letter-spacing:-.05em}
.nums span{font-size:14px;color:var(--muted)}
h2.sec{font:600 22px 'Outfit';border-top:2px solid #111;padding-top:8px;margin:0 0 6px}
.next{margin-bottom:30px}
.next .n{display:grid;grid-template-columns:1fr auto auto;gap:18px;align-items:baseline;padding:10px 0;border-bottom:1px solid #ccc}
.next .n .dot{display:none}
.next .n b{font:600 24px 'Outfit'}.next .n span{color:var(--muted)}
.next .n em{font:700 12px 'Instrument Sans';font-style:normal;letter-spacing:.08em;text-transform:uppercase}
.wk{display:grid;grid-template-columns:104px 1fr;padding:9px 0;border-bottom:1px solid #ddd}
.wk .w{font:600 16px 'Outfit'}.wk .w small{display:block;font:400 12px 'Instrument Sans';color:var(--muted)}
.ds{display:flex;gap:6px;flex-wrap:wrap}
.d{border:1px solid #111;padding:3px 10px;font-size:12.5px;color:#555;background:transparent}
.d b{display:block;color:#111;font:600 14px 'Outfit'}
.d.p{background:#111;color:#bbb}.d.p b{color:#fff}
.d.s{background:var(--acc2)}
svg.court{display:none}
.big{font:700 150px/0.88 'Outfit';letter-spacing:-.05em}
.stat-l{color:var(--muted)}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}
.cell{aspect-ratio:1.5;display:flex;flex-direction:column;justify-content:flex-end;padding:8px 12px;font:700 30px 'Outfit';color:#111;position:relative}
.cell small{font:400 11px 'Instrument Sans';color:#333}
.mrow{display:grid;grid-template-columns:1fr auto auto;gap:18px;padding:10px 0;border-bottom:1px solid #ccc;align-items:baseline}
.mrow b{font:600 20px 'Outfit'}.mrow span{color:var(--muted)}.mrow em{font:700 20px 'Outfit';font-style:normal}
'''
EXTRA = {'A': A, 'B': B, 'C': C, 'D': A}

def court_svg(stroke):
    return f'''<svg class="court" viewBox="0 0 400 300" fill="none" stroke="{stroke}" stroke-width="1.5">
<rect x="20" y="10" width="360" height="280"/><path d="M110 10 V40 A90 90 0 0 0 290 40 V10" /><path d="M80 10 V50 A120 120 0 0 0 320 50 V10" stroke-dasharray="6 6"/>
<path d="M190 10 v14 M210 10 v14"/><circle cx="200" cy="108" r="3"/></svg>'''

def page(key, body, w, h):
    t = THEMES[key]
    return f'''<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width={w}"><style>{FONTS}
:root{{{t['vars']}}}
{BASE}{EXTRA[key]}</style><body style="width:{w}px;min-height:{h}px">{body}</body></html>'''

def side(active, key):
    items = [('Översikt', 'Översikt'), ('Planera pass', 'Planera pass'), ('Nytt pass', 'Nytt pass'), ('Ny övning', 'Ny övning')]
    links = ''.join(f'<a class="{"on" if n == active else ""}">{l}</a>' for n, l in items)
    return f'''<nav class="side"><div class="brand">{'PracticePlanner' if active in ('Översikt',) else 'Tracker'}</div><div class="sub">Handbollssviten</div>{links}<div class="grow"></div><a>⌂ Hem</a><a>⬇ Exportera backup</a><div class="foot">v1.6</div></nav>'''

WEEKS = [
    ('Vecka 47', '16 nov', [('Victoria tis – nr 13', 'tis 17 nov', 'p'), ('Tuna ons – nr 13', 'ons 18 nov', 'p'), ('Hedda lör – nr 14', 'lör 21 nov', 's')]),
    ('Vecka 48', '23 nov', [('Victoria tis – nr 14', 'tis 24 nov', 's'), ('Tuna ons – nr 14', 'ons 25 nov', ''), ('Hedda lör – nr 15', 'lör 28 nov', '')]),
    ('Vecka 49', '30 nov', [('Victoria tis – nr 15', 'tis 1 dec', ''), ('Tuna ons – nr 15', 'ons 2 dec', ''), ('Hedda lör – nr 16', 'lör 5 dec', '')]),
    ('Vecka 50', '7 dec', [('Victoria tis – nr 16', 'tis 8 dec', ''), ('Tuna ons – nr 16', 'ons 9 dec', '')]),
]
STAT = {'p': 'Planerad', 's': 'Påbörjad', '': 'Inte planerad'}

def pp_screen(key):
    stroke = {'A': '#3a3e33', 'B': '#1f3fd0', 'C': '#111', 'D': '#d3ccb8'}[key]
    nxt = [('Victoria tis – nr 14', 'tisdag 24 nov, 17:30', 's'), ('Tuna ons – nr 14', 'onsdag 25 nov, 17:30', ''), ('Hedda lör – nr 15', 'lördag 28 nov, 11:00', '')]
    nx = ''.join(f'<div class="n"><i class="dot {c}"></i><b>{a}</b><span>{b}</span><em>{STAT[c]}</em></div>' for a, b, c in nxt)
    wk = ''.join(f'<div class="wk"><div class="w">{w}<small>{d}</small></div><div class="ds">' + ''.join(f'<div class="d {c}"><b>{a}</b>{b}</div>' for a, b, c in ds) + '</div></div>' for w, d, ds in WEEKS)
    head = f'''<div class="kick">Säsong</div><h1>2026/27</h1><p class="lead">Tisdag Victoria 17:30, onsdag Tuna 17:30, lördag Hedda 11:00. Välj en träning för att planera den.</p>'''
    nums = '<div class="nums"><div><b>103</b><span>träningar i säsongen</span></div><div><b>38</b><span>planerade</span></div><div><b>65</b><span>kvar att planera</span></div><div><b>41</b><span>kvar från idag</span></div></div>'
    if key == 'B':
        inner = f'''<div class="top"><div class="kick">Säsong</div><h1 style="font-size:30px">2026/27</h1></div><div class="pad"><p class="lead" style="margin-top:0">Tisdag Victoria 17:30, onsdag Tuna 17:30, lördag Hedda 11:00. Välj en träning för att planera den.</p>{nums}<h2 class="sec">Nästa träningar</h2><div class="next">{nx}</div><h2 class="sec">Hela säsongen</h2>{wk}</div>'''
    else:
        inner = f'''{head}{nums}<h2 class="sec">Nästa träningar</h2><div class="next">{nx}</div><h2 class="sec">Hela säsongen</h2>{wk}'''
    return page(key, f'<div class="app">{side("Översikt", key)}<main>{court_svg(stroke)}<div style="position:relative">{inner}</div></main></div>', 1180, 760)

ZONES = [[71, 64, 58], [82, 77, 69], [88, 91, 74]]
def tracker_screen(key):
    def cell(v):
        a = (100 - v) / 45  # lägre räddningsprocent = starkare färg
        a = max(.08, min(.95, a))
        col = {'A': '255,91,46', 'B': '31,63,208', 'C': '17,17,17', 'D': '240,80,26'}[key]
        txt = '#fff' if (key in 'BC' and a > .55) else 'var(--text)'
        extra = ';outline:3px solid var(--acc2);outline-offset:-3px' if (key == 'B' and v == 58) else ''
        bg = f'rgba({col},{a:.2f})' if key != 'C' else f'rgba(226,245,138,{1 - a:.2f})'
        if key == 'C': bg = '#e2f58a' if v >= 80 else ('#f3f8c9' if v >= 70 else '#111'); txt = '#fff' if v < 70 else '#111'
        return f'<div class="cell" style="background:{bg};color:{txt}{extra}">{v} %<small>räddat</small></div>'
    grid = '<div class="grid3">' + ''.join(cell(v) for r in ZONES for v in r) + '</div>'
    matches = [('mot Lugi Gul', '8 nov', '14 av 19', '74 %'), ('mot Eslöv', '1 nov', '12 av 18', '67 %'), ('mot Hästveda', '25 okt', '17 av 22', '77 %'), ('mot Ystad', '18 okt', '13 av 20', '65 %')]
    ml = ''.join(f'<div class="mrow"><b>{a}</b><span>{b} · {c}</span><em>{d}</em></div>' for a, b, c, d in matches)
    stroke = {'A': '#3a3e33', 'B': '#1f3fd0', 'C': '#111', 'D': '#d3ccb8'}[key]
    left = f'''<div class="kick">Målvakt</div><h1 style="margin-bottom:24px">Nr 1 · Säsongen</h1>
<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:40px;align-items:start">
<div><div class="big">73<span style="font-size:.4em;letter-spacing:0">&nbsp;%</span></div><div class="stat-l" style="margin:6px 0 24px">räddningsprocent · 142 skott, 104 räddningar, 38 mål</div>
<h2 class="sec">Senaste matcherna</h2>{ml}</div>
<div><h2 class="sec">Var skotten kommer</h2>{grid}<div class="stat-l" style="font-size:12px;margin-top:8px">Målet sett framifrån. Mörkare = lägre räddningsprocent.</div></div></div>'''
    if key == 'B':
        left = f'<div class="top"><div class="kick">Målvakt</div><h1 style="font-size:30px;margin:0">Nr 1 · Säsongen</h1></div><div class="pad">' + left.split('</h1>',1)[1] + '</div>'
        left = left.replace('<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:40px;align-items:start">','<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:40px;align-items:start;margin-top:8px">')
    return page(key, f'<div class="app">{side("Statistik", key).replace("PracticePlanner","Tracker")}<main>{court_svg(stroke)}<div style="position:relative">{left}</div></main></div>', 1180, 760)

# ---------- startsidor ----------
def hub_A():
    tiles = ''
    for i, (n, d, tag) in enumerate(APPS):
        big = i == 3
        t = f'<span class="tag" style="color:var(--acc)">{tag}</span>' if tag else ''
        dim = ' style="opacity:.45"' if tag == 'Under utveckling' else ''
        tiles += f'''<a class="tl{' hero' if big else ''}"{dim}><div class="ix">{i + 1:02d}</div><div><h3>{n}{t}</h3><p>{d}</p></div><div class="ar">→</div></a>'''
    mat = ''.join(f'<a class="ml"><h3>{n}</h3><p>{d}</p></a>' for n, d in MATERIAL)
    css = '''
body{background:var(--bg)}.hub{padding:48px 56px 56px;position:relative;overflow:hidden}
.hub .wm{font:700 11px 'Instrument Sans';letter-spacing:.22em;text-transform:uppercase;color:var(--muted);display:flex;justify-content:space-between}
.hub h1{font:600 76px/0.98 'Outfit';letter-spacing:-.03em;margin:30px 0 8px}
.hub h1 em{font-style:normal;color:var(--acc)}
.hub .lead{color:var(--muted);margin:0 0 36px;max-width:480px}
.hub .lab{font:700 11px 'Instrument Sans';letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin:0 0 12px}
.tiles{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-bottom:34px}
.tl{grid-column:span 2;border:1px solid var(--line);padding:18px 18px 16px;display:flex;flex-direction:column;gap:30px;min-height:178px;position:relative;background:var(--panel)}
.tl.hero{grid-column:span 4;background:var(--acc);color:var(--onacc);border-color:var(--acc)}
.tl.hero p,.tl.hero .ix{color:rgba(13,14,11,.72)}.tl.hero .tag{color:var(--onacc)!important;border:1px solid var(--onacc);padding:2px 6px}
.tl:nth-child(1),.tl:nth-child(2){grid-column:span 3}
.tl:nth-child(5){grid-column:span 6;min-height:96px;flex-direction:row;align-items:flex-end;gap:30px}
.ix{font:500 15px 'Outfit';color:var(--muted)}
.tl h3{font:600 26px/1.1 'Outfit'}.tl p{margin:6px 0 0;color:var(--muted);font-size:14px;max-width:340px}
.tl .ar{position:absolute;right:16px;bottom:12px;font:400 22px 'Outfit'}
.mats{border-top:1px solid var(--line)}
.ml{display:grid;grid-template-columns:260px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid var(--line);align-items:baseline}
.ml h3{font:500 20px 'Outfit'}.ml p{margin:0;color:var(--muted)}
.hub svg.court{right:-150px;top:10px;width:560px;opacity:.35}
'''
    return css, f'''<div class="hub">{court_svg('#3a3e33')}<div class="wm"><span>Handbollssviten</span><span>2026/27</span></div><div style="position:relative"><h1>Verktyg för<br>tränare<em>.</em></h1><p class="lead">Planera, följ upp och träna. Allt ligger på din enhet.</p><div class="lab">Verktyg</div><div class="tiles">{tiles}</div><div class="lab">Material</div><div class="mats">{mat}</div></div></div>'''

def hub_B():
    rows = ''
    for i, (n, d, tag) in enumerate(APPS):
        t = f'<span class="tag" style="border:1px solid var(--text);padding:2px 6px">{tag}</span>' if tag else ''
        hl = ' hl' if i == 3 else ''
        dim = ' style="opacity:.4"' if tag == 'Under utveckling' else ''
        rows += f'<a class="r{hl}"{dim}><span class="no">{i + 1}</span><span class="nm">{n}{t}</span><span class="ds2">{d}</span><span class="ar">→</span></a>'
    mat = ''.join(f'<a class="r2"><span class="nm">{n}</span><span class="ds2">{d}</span></a>' for n, d in MATERIAL)
    css = '''
.hub{padding:0 0 50px}
.hub .bar{background:var(--text);color:var(--bg);padding:16px 56px;display:flex;justify-content:space-between;font:700 11px 'Instrument Sans';letter-spacing:.2em;text-transform:uppercase}
.hub .hd{padding:40px 56px 26px;border-bottom:6px solid var(--text);display:flex;justify-content:space-between;align-items:flex-end}
.hub h1{font:700 70px/0.95 'Outfit';letter-spacing:-.03em}
.hub .hd p{margin:0;max-width:230px;color:var(--muted);font-size:14px}
.hub .lab{font:700 12px 'Instrument Sans';letter-spacing:.16em;text-transform:uppercase;padding:26px 56px 8px}
.r{display:grid;grid-template-columns:44px 270px 1fr 30px;padding:16px 56px;border-top:1px solid rgba(18,22,27,.3);align-items:baseline;gap:8px}
.r:last-child{border-bottom:1px solid rgba(18,22,27,.3)}
.r.hl{background:var(--acc2)}
.no{font:700 20px 'Outfit';color:var(--acc)}
.nm{font:600 26px 'Outfit'}.ds2{color:var(--muted);font-size:14px}.hl .ds2{color:#3a3300}
.ar{font:400 22px 'Outfit';text-align:right}
.r2{display:grid;grid-template-columns:314px 1fr;padding:12px 56px;border-top:1px solid rgba(18,22,27,.2)}
.r2 .nm{font:600 20px 'Outfit'}
.hub svg.court{position:static;display:block;width:150px;opacity:1;margin:0}
.sk{display:flex;gap:16px;padding:22px 56px 0;align-items:center;color:var(--muted);font-size:13px}
'''
    return css, f'''<div class="hub"><div class="bar"><span>Handbollssviten</span><span>Säsong 2026/27</span></div><div class="hd"><h1>Verktyg för<br>tränare</h1><p>Planera, följ upp och träna. Allt sparas på din enhet.</p></div><div class="lab">Verktyg</div>{rows}<div class="lab">Material</div>{mat}<div class="sk">{court_svg('#1f3fd0')}<span>Skiss: halv plan med 6 m och 9 m.<br>Mönstret återkommer i apparna.</span></div></div>'''

def hub_C():
    rows = ''
    for i, (n, d, tag) in enumerate(APPS):
        t = f'<span class="tg">{tag}</span>' if tag else '<span></span>'
        dim = ' style="opacity:.35"' if tag == 'Under utveckling' else ''
        rows += f'<a class="r"{dim}><span class="nm">{n}</span>{t}<span class="ds2">{d}</span><span class="ar">↗</span></a>'
    mat = ''.join(f'<a class="r2"><span>{n}</span><span class="ds2">{d}</span></a>' for n, d in MATERIAL)
    css = '''
body{background:var(--acc2)}
.hub{padding:44px 56px 50px}
.hub .wm{font:700 12px 'Instrument Sans';letter-spacing:.2em;text-transform:uppercase;display:flex;justify-content:space-between;border-bottom:2px solid #111;padding-bottom:10px}
.hub h1{font:700 118px/0.86 'Outfit';letter-spacing:-.05em;margin:34px 0 22px}
.hub .lead{max-width:420px;margin:0 0 40px;font-size:17px}
.r{display:grid;grid-template-columns:1fr 150px 330px 28px;gap:16px;align-items:baseline;border-top:2px solid #111;padding:12px 0}
.tg{justify-self:start}
.nm{font:600 40px/1 'Outfit';letter-spacing:-.02em}.ds2{font-size:14px}.ar{font:500 26px 'Outfit';text-align:right}
.tg{font:700 10px 'Instrument Sans';letter-spacing:.12em;text-transform:uppercase;background:#111;color:var(--acc2);padding:3px 7px}
.mt{margin-top:38px;font:700 12px 'Instrument Sans';letter-spacing:.2em;text-transform:uppercase;border-bottom:2px solid #111;padding-bottom:6px}
.r2{display:grid;grid-template-columns:1fr 360px;padding:9px 0;border-bottom:1px solid rgba(17,17,17,.35);font:600 22px 'Outfit'}
.r2 .ds2{font:400 14px 'Instrument Sans'}
'''
    return css, f'''<div class="hub"><div class="wm"><span>Handbollssviten</span><span>Säsong 2026/27</span></div><h1>Verktyg<br>för tränare.</h1><p class="lead">Planera, följ upp och träna. Allt ligger på din enhet.</p>{rows}<div class="mt">Material</div>{mat}</div>'''

def hub_D():
    c, b = hub_A()
    return c, b.replace('#3a3e33', '#d3ccb8')
HUBS = {'A': hub_A, 'B': hub_B, 'C': hub_C, 'D': hub_D}
for k in 'ABCD':
    css, body = HUBS[k]()
    t = THEMES[k]
    open(f'{HERE}/hub_{k}.html', 'w', encoding='utf-8').write(
        f'<!doctype html><html lang="sv"><meta charset="utf-8"><style>{FONTS}:root{{{t["vars"]}}}{BASE}{EXTRA[k]}{css}</style><body style="width:900px">{body}</body></html>')
    open(f'{HERE}/pp_{k}.html', 'w', encoding='utf-8').write(pp_screen(k))
    open(f'{HERE}/trk_{k}.html', 'w', encoding='utf-8').write(tracker_screen(k))
print('klart')
