#!/usr/bin/env python3
"""Bygger svitens ikoner från ett enda ställe.

Kör:  python3 tools/bygg_ikoner.py

Skriver ikoner/<app>.svg, lägger ikonerna i svitband.js, kopierar bandet till
alla appar, sätter flikikonen i varje app och på startsidan och fyller startsidans kort. Apparnas repon
förväntas ligga bredvid sviterepot. Bygg om Teambuilder och Matchanalys efteråt.

Ikonerna har genomskinlig bakgrund. Det som är mörkt i dem är currentColor, så
att det kan bli vitt på mörk botten. Springor och sömmar är urklipp.
"""
import itertools
import re
import urllib.parse
from pathlib import Path

SVIT = Path(__file__).resolve().parent.parent
ROT = SVIT.parent
G = '#fcab00'          # svitens gula
MORK = '#232427'       # det mörka i ikonerna på ljus botten

# sömmarna i bollen, ritade kring mittpunkten 505,352 med radien 328
SOMMAR = ('M507 293L368 221L259 287L262 437L369 503L507 425Z M507 293L636 215L740 268L744 440L645 503L507 425M368 221L410'
          ' 80Q500 66 580 80L636 215 M369 503L421 637Q505 646 600 637L645 503M410 80L360 44 M580 80L634 44 M259 287L180 2'
          '38 M740 268L822 218 M262 437L188 482 M744 440L826 480 M421 637L388 672 M600 637L628 670')

prefix = 'm'
nr = itertools.count()

def urklipp(innehall, hal):
    i = f'{prefix}{next(nr)}'
    r = 'x="-30" y="-30" width="60" height="60"'
    return (f'<mask id="{i}" maskUnits="userSpaceOnUse" {r}><rect {r} fill="#fff"/>{hal}</mask>'
            f'<g mask="url(#{i})">{innehall}</g>')

def klot(r, cx=0, cy=0, somm=1.35):
    s = r / 328
    hal = (f'<path transform="translate({cx} {cy}) scale({s}) translate(-505 -352)" d="{SOMMAR}" fill="none" stroke="#000" '
           f'stroke-width="{somm/s:.0f}" stroke-linejoin="round" stroke-linecap="round"/>')
    return urklipp(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{G}"/>', hal)

def boll():  return klot(19)
def mal():   return f'<path d="M-18 15V-13H18V15" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/>' + klot(8.8, 5.5, 0, 1.05)
TROJA = 'M-7 -13L-3 -15Q0 -11 3 -15L7 -13L14 -8L10 -1L7 -3V14H-7V-3L-10 -1L-14 -8Z'
def trojor():
    return (urklipp(f'<path transform="translate(7 -3)" d="{TROJA}" fill="currentColor"/>',
                    f'<path transform="translate(-6 3)" d="{TROJA}" fill="#000" stroke="#000" stroke-width="5" stroke-linejoin="round"/>')
            + f'<path transform="translate(-6 3)" d="{TROJA}" fill="{G}"/>')
def spel():
    return (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="5">'
            f'<circle cx="-11" cy="11" r="6" stroke="currentColor"/><path d="M-9 1Q-6 -13 12 -13" stroke="{G}"/><path d="M6 -20L14 -13L6 -6" stroke="{G}"/>'
            f'<path d="M5 5L17 17M17 5L5 17" stroke="currentColor"/></g>')
KON = 'M-4 -16H4L12 10H15Q16 10 16 11V14Q16 15 15 15H-15Q-16 15 -16 14V11Q-16 10 -15 10H-12Z'
RAND = 'M-7.1 -6H7.1L9 0H-9Z'
def koner():
    bak = 'translate(6 -4)'; fram = 'translate(-5 4)'
    return (urklipp(f'<path transform="{bak}" d="{KON}" fill="currentColor"/>',
                    f'<path transform="{bak}" d="{RAND}" fill="#000"/><path transform="{fram}" d="{KON}" fill="#000" stroke="#000" stroke-width="5" stroke-linejoin="round"/>')
            + urklipp(f'<path transform="{fram}" d="{KON}" fill="{G}"/>', f'<path transform="{fram}" d="{RAND}" fill="#000"/>'))

def med_glas(bakgrund, hal, x=9, y=8):
    form = '<circle r="9.5"/><path d="M7 7L13 13"/>'
    glapp = f'<g transform="translate({x} {y})" fill="#000" stroke="#000" stroke-width="10" stroke-linecap="round">{form}</g>'
    return (urklipp(bakgrund, hal + glapp)
            + f'<g transform="translate({x} {y})" fill="none" stroke="{G}" stroke-width="5" stroke-linecap="round">{form}</g>')

def plan():   # handbollsplan uppifrån: målgårdar (6 m), frikastlinjer (9 m) och mittlinje
    sex = 'M-23 -17A7 7 0 0 1 -16 -10V-6A7 7 0 0 1 -23 1'
    nio = 'M-23 -20.5A10.5 10.5 0 0 1 -12.5 -10V-6A10.5 10.5 0 0 1 -23 4.5'
    halva = (f'<path d="{sex}" stroke-width="2"/><path d="{nio}" stroke-width="1.6" stroke-dasharray="2.6 2"/>')
    linjer = (f'<g fill="none" stroke="#000">{halva}<g transform="translate(-3 0) scale(-1 1)">{halva}</g>'
              f'<path d="M-1.5 -21V5" stroke-width="2"/></g>')
    return med_glas(f'<rect x="-23" y="-21" width="43" height="26" rx="2" fill="currentColor"/>', linjer, 11, 11)

def pil():
    return med_glas(f'<path d="M-21 -21L11 -5L-21 11Z" fill="currentColor" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/>', '', 11, 11)


# nyckeln är appens data-app, 'hem' är sviten själv
IKONER = {'hem': boll, 'tracker': mal, 'teambuilder': trojor, 'playbook': spel,
          'practiceplanner': koner, 'matchanalys': plan, 'videoanalys': pil}

APPFILER = {
    'tracker': 'handball_g_trk/handball_g_trk_ipad.html',
    'teambuilder': 'teambuilder-handboll/src/shell.html',
    'playbook': 'playbook-handboll/playbook.html',
    'practiceplanner': 'practiceplanner/practiceplanner.html',
    'matchanalys': 'match_summary/src/index.template.html',
    'videoanalys': 'videoanalys/videoanalys.html',
}


def inre(namn, pre):
    global prefix, nr
    prefix, nr = pre, itertools.count()
    return IKONER[namn]()


def fil(namn):
    """Fristående SVG: det mörka blir vitt när webbläsaren har mörkt tema."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-25 -25 52 52">'
            f'<style>svg{{color:{MORK}}}@media (prefers-color-scheme:dark){{svg{{color:#fff}}}}</style>'
            + inre(namn, 'i') + '</svg>')


def flikikon(namn):
    data = urllib.parse.quote(fil(namn), safe=" =:/,;()-.'{}@")
    return f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,{data}">'


def satt_flikikon(sida, namn):
    text = sida.read_text(encoding='utf-8')
    rad = flikikon(namn)
    ny, n = re.subn(r'<link rel="icon"[^\n]*?">', lambda m: rad, text, count=1)
    if not n:
        ny, n = re.subn(r'(<meta name="viewport"[^\n]*>\n)', lambda m: m.group(1) + rad + '\n', text, count=1)
    assert n == 1, f'hittar ingen plats för flikikonen i {sida}'
    sida.write_text(ny, encoding='utf-8', newline='')


def satt_kortikoner(sida):
    """Startsidans kort: <span class="ik" data-ik="app"></span> fylls med ikonen. Det mörka följer textfärgen."""
    def fyll(m):
        namn = m.group(2)
        return f'{m.group(1)}<svg viewBox="-25 -25 52 52" aria-hidden="true">{inre(namn, "kort-" + namn + "-")}</svg>{m.group(3)}'
    text, n = re.subn(r'(<span class="ik" data-ik="([a-z]+)">).*?(</span>)', fyll, sida.read_text(encoding='utf-8'))
    assert n == 6, f'väntade sex kort i {sida}, hittade {n}'
    sida.write_text(text, encoding='utf-8', newline='')


def main():
    (SVIT / 'ikoner').mkdir(exist_ok=True)
    for namn in IKONER:
        ut = 'svit' if namn == 'hem' else namn
        (SVIT / 'ikoner' / f'{ut}.svg').write_text(fil(namn) + '\n', encoding='utf-8')

    band = SVIT / 'svitband.js'
    delar = []
    for namn in IKONER:
        svg = f'<svg viewBox="-25 -25 52 52" aria-hidden="true">{inre(namn, "sbi-" + namn + "-")}</svg>'
        assert '`' not in svg and '"' in svg and "'" not in svg
        delar.append(f"{namn}: '{svg}'")
    text, n = re.subn(r'^  var IKONER = \{.*\};$', lambda m: '  var IKONER = {' + ', '.join(delar) + '};',
                      band.read_text(encoding='utf-8'), flags=re.M)
    assert n == 1, 'svitband.js saknar raden "var IKONER = {...};"'
    band.write_text(text, encoding='utf-8', newline='')

    satt_flikikon(SVIT / 'index.html', 'hem')
    satt_kortikoner(SVIT / 'index.html')
    for namn, stig in APPFILER.items():
        sida = ROT / stig
        if not sida.exists():
            print('saknas, hoppar över:', sida)
            continue
        satt_flikikon(sida, namn)
        html, n = re.subn(r'(<script data-app="%s">\n?).*?(\n?</script>)' % namn,
                          lambda m: m.group(1) + text.strip() + m.group(2),
                          sida.read_text(encoding='utf-8'), count=1, flags=re.S)
        assert n == 1, f'hittar inte bandet i {sida}'
        sida.write_text(html, encoding='utf-8', newline='')
        print('klar:', stig)


if __name__ == '__main__':
    main()
