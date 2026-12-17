#!/usr/bin/env python3
"""Genereert kaarten.html: 106 printbare kerst-dobbelspelkaarten (MTG-formaat, 2x4 per A4 liggend)."""
import html
from pathlib import Path

CATS = {
    "reactie":   {"label": "Reactie",        "color": "#6a2c91", "light": "#b98fd6", "icon": "⚡"},
    "bordspel":  {"label": "Actie",          "color": "#8a5a2b", "light": "#d9b48a", "icon": "♜"},
    "gok":       {"label": "Gok",            "color": "#1f1f1f", "light": "#d4af37", "icon": "🎲"},
    "iedereen":  {"label": "Iedereen",       "color": "#8c9ba5", "light": "#e9eef1", "icon": "✦"},
    "ontvangen": {"label": "Ontvangen",      "color": "#1f6b34", "light": "#8fcf9c", "icon": "▼"},
    "geven":     {"label": "Geven",          "color": "#a3161a", "light": "#ef9a9a", "icon": "▲"},
    "ruilen":    {"label": "Ruilen",         "color": "#1c4f96", "light": "#90b4e8", "icon": "⇄"},
}

cards = []


def add(cat, title, art, text, sub="", trigger=None, n=1):
    for _ in range(n):
        cards.append(dict(cat=cat, title=title, art=art, text=text, sub=sub, trigger=trigger))


# ---------- Reacties (32) ----------
add("reactie", "+2", "<b class='bigtxt'>+2</b>", sub="Uno", n=5,
    trigger="Jij pakt een cadeau van iemand, óf iemand pakt een cadeau van jou.",
    text="<b>Jij pakt:</b> pak er nog 2 extra van die persoon.<br>"
         "<b>Iemand pakt van jou:</b> dat gaat niet door, en die persoon geeft jóu 1 cadeau.<br>"
         "<b>Stapelen:</b> reageert iemand met een +2, dan draait het om en wordt het +4, dan +6, enz.")
add("reactie", "De Rover", "🦝", sub="Catan", n=3,
    trigger="Iemand komt op 5 of meer cadeaus.",
    text="Die persoon geeft de helft van de cadeaus (naar beneden afgerond) aan iemand die jij kiest.")
add("reactie", "Grootste Riddermacht", "🛡️", sub="Catan", n=3,
    trigger="Er wordt een Rover of een Iedereen-kaart gespeeld.",
    text="Die kaart geldt niet voor jou.")
add("reactie", "Keer Om", "🔄", sub="Uno", n=3,
    trigger="Iemand pakt een cadeau van jou.",
    text="In plaats daarvan pak jij een cadeau van die persoon.")
add("reactie", "Kom-vrij-kaart", "🗝️", sub="Monopoly", n=3,
    trigger="Je moet naar de Gevangenis, de Put of de Herberg, of je moet een cadeau weggeven.",
    text="Dat gebeurt niet.")
add("reactie", "Hinderlaag", "🏹", sub="Risk", n=3,
    trigger="Iemand doet een Aanval of Belegering op jou.",
    text="Jij gooit 2 keer. De hoogste worp telt.")
add("reactie", "Nee!", "🚫", n=2,
    trigger="Iemand trekt een actiekaart of speelt een reactie.",
    text="Die kaart heeft geen effect.")
add("reactie", "Omleiden", "↪️", n=2,
    trigger="Iemand pakt een cadeau van jou.",
    text="Die persoon pakt het in plaats daarvan van iemand die jij aanwijst.")
add("reactie", "Herkansing", "🍀", n=2,
    trigger="Jij gooit voor een gok, Aanval of Belegering.",
    text="Je mag opnieuw gooien.")
add("reactie", "Saboteur", "🧨", n=2,
    trigger="Iemand anders gooit voor een gok, Aanval of Belegering.",
    text="Die persoon moet opnieuw gooien.")
add("reactie", "Meelifter", "🛷", n=2,
    trigger="Iemand anders wint een Alles-of-Niets-gok.",
    text="Jij pakt ook 1 cadeau van dezelfde persoon.")
add("reactie", "Echo", "🔔", n=2,
    trigger="Iemand trekt een actiekaart.",
    text="Jij voert die kaart ook uit, voor jezelf.")

# ---------- Bordspelacties (33) ----------
B = [
    ("Monopolie", "🎩", "Catan", "Noem een soort cadeau, bijv. <i>rond</i>, <i>zacht</i> of <i>in rood papier</i>. Iedereen die zo'n cadeau heeft, geeft er 1 aan jou."),
    ("Haven", "⚓", "Catan", "Geef 2 van jouw cadeaus aan iemand. Kies daarna 1 cadeau van die persoon voor jezelf."),
    ("Ga naar de Gevangenis", "🔒", "Monopoly", "Sla 2 beurten over. Zolang je vastzit, mag niemand cadeaus van je pakken."),
    ("Je Bent Jarig", "🎂", "Monopoly", "Iedereen met meer cadeaus dan jij geeft je er 1."),
    ("De Put", "🕳️", "Ganzenbord", "Je mag niets geven of ontvangen, totdat iemand anders een 1 gooit."),
    ("De Herberg", "☕", "Ganzenbord", "Sla 1 beurt over. Even warme chocomel drinken."),
    ("Aanval", "⚔️", "Risk", "Kies een tegenstander. Gooi allebei: de hoogste worp pakt 1 cadeau van de laagste. Gelijk? De verdediger wint."),
    ("Belegering", "🏰", "Risk", "Kies een buur en gooi 3 keer. Bij elke 1 of 6 pak je 1 cadeau van die buur."),
    ("Bondgenoot", "🤝", "Risk", "Kies een bondgenoot. Jullie pakken allebei 1 cadeau van iemand naar keuze."),
    ("Beschuldiging", "🔍", "Cluedo", "Wijs een cadeau aan en raad wie het heeft meegenomen. Goed geraden? Dan is het van jou."),
    ("Terug naar Huis", "🏠", "Mens-erger-je-niet", "Het laatste cadeau dat jij kreeg, gaat terug naar de vorige eigenaar."),
]
for t, a, s, x in B:
    add("bordspel", t, a, x, sub=s, n=3)

# ---------- Alles of Niets (12) ----------
G = [
    ("Links", "Geef 1 aan de persoon links van je.", "Pak 2 van de persoon links van je."),
    ("Rechts", "Geef 1 aan de persoon rechts van je.", "Pak 2 van de persoon rechts van je."),
    ("Overkant", "Geef 1 aan de persoon tegenover je.", "Pak 2 van de persoon tegenover je."),
    ("Vrije Keus", "Geef 1 aan iemand naar keuze.", "Pak 2 van iemand naar keuze."),
    ("Robin Hood", "Geef 1 aan de persoon met de minste cadeaus.", "Pak 2 van de persoon met de meeste cadeaus."),
    ("Jong & Oud", "Geef 1 aan de jongste speler.", "Pak 2 van de oudste speler."),
    ("Verre Vriend", "Geef 1 aan wie het verst van je af zit.", "Pak 2 van wie het verst van je af zit."),
    ("Buren", "Geef 1 aan een buur naar keuze.", "Pak 1 van <b>beide</b> buren."),
    ("Duel", "Kies vóór het gooien een speler. Geef die persoon 1.", "Pak 2 van die persoon."),
    ("Rijkdom", "Geef 1 aan de persoon met de meeste cadeaus.", "Pak 2 van de persoon met de meeste cadeaus."),
    ("Groot of Klein", "Geef je grootste cadeau aan iemand naar keuze.", "Pak de 2 kleinste cadeaus van iemand naar keuze."),
    ("Zessengooier", "Geef 1 aan wie het laatst een 6 gooide.", "Pak 2 van wie het laatst een 6 gooide."),
]
for t, lo, hi in G:
    add("gok", "Alles of Niets", "🎲", sub=t, text=(
        "<b>Waag een gok! Gooi nog een keer.</b>"
        f"<div class='roll lo'><span>1–3</span>{lo}</div>"
        f"<div class='roll hi'><span>4–6</span>{hi}</div>"
        "<div class='note'>Durf je niet? Geef deze kaart aan iemand anders.</div>"))

# ---------- Iedereen (6) ----------
for t, a, x in [
    ("Door naar Links", "⬅️", "Iedereen geeft 1 cadeau door naar links."),
    ("Door naar Rechts", "➡️", "Iedereen geeft 1 cadeau door naar rechts."),
    ("Alles Schuift", "🔁", "Iedereen schuift <b>alle</b> cadeaus 1 plek op naar rechts."),
    ("Andersom", "🔃", "De speelrichting draait om."),
    ("Eerlijk Delen", "⚖️", "Iedereen met meer dan 3 cadeaus geeft er 1 aan de persoon met de minste."),
    ("Stoelendans", "🪑", "Iedereen schuift 2 plekken op. De cadeaus blijven liggen!"),
]:
    add("iedereen", t, a, x)

# ---------- Ontvangen (9) ----------
for t, a, x in [
    ("Van Links", "🎁", "de persoon links van je"),
    ("Van Rechts", "🧦", "de persoon rechts van je"),
    ("Van de Overkant", "🧸", "de persoon tegenover je"),
    ("Vrije Keus", "🎀", "iemand naar keuze"),
    ("Grote Stapel", "⛄", "de persoon met de meeste cadeaus"),
    ("Jong Geleerd", "🍪", "de jongste speler"),
    ("Na de Taart", "🧁", "de persoon die het laatst jarig was"),
    ("Snelle Hand", "✋", "de persoon die als eerste de dobbelsteen aanraakt"),
    ("Twee Verder", "🦌", "de persoon die 2 plekken links van je zit"),
]:
    add("ontvangen", t, a, f"Pak een cadeau van {x}.")

# ---------- Geven (9) ----------
for t, a, x in [
    ("Naar Links", "🎄", "Geef een cadeau aan de persoon links van je."),
    ("Naar Rechts", "🕯️", "Geef een cadeau aan de persoon rechts van je."),
    ("Naar de Overkant", "❄️", "Geef een cadeau aan de persoon tegenover je."),
    ("Vrije Keus", "💝", "Geef een cadeau aan iemand naar keuze."),
    ("Kerstgedachte", "🤗", "Geef een cadeau aan de persoon met de minste cadeaus."),
    ("Bijna Jarig", "🎈", "Geef een cadeau aan de persoon die als eerstvolgende jarig is."),
    ("Kleurmatch", "🎨", "Geef een cadeau aan iemand met dezelfde kleur kleding als jij."),
    ("Groot Gebaar", "🌟", "Geef je <b>grootste</b> cadeau aan iemand naar keuze."),
    ("Nog Niks Gehad", "🧑‍🎄", "Geef een cadeau aan iemand die nog geen kaartje heeft gehad."),
]:
    add("geven", t, a, x)

# ---------- Ruilen (5) ----------
for t, a, x in [
    ("Ruil Overkant", "🔀", "Ruil een cadeau met de persoon tegenover je."),
    ("Ruil Vrij", "🤲", "Ruil een cadeau met iemand naar keuze."),
    ("Grote Ruil", "📦", "Ruil <b>al</b> je cadeaus met de persoon links van je."),
    ("Groot voor Klein", "🔃", "Ruil je grootste cadeau tegen het kleinste cadeau van iemand naar keuze."),
    ("Blinde Ruil", "🙈", "Doe je ogen dicht. De persoon rechts van je kiest welk cadeau van jou weggaat en wat je terugkrijgt."),
]:
    add("ruilen", t, a, x)

TOTAL = len(cards)
assert TOTAL == 106, TOTAL

# ---------- Spelregelkaarten (vullen lege plekken op laatste vel) ----------
rules = [
    dict(cat="iedereen", title="Spelregels", art="📜", sub="Hoe speel je?", trigger=None, rules=True,
         text="<b>Ronde 1:</b> gooi om de beurt. Bij een 1 of 6 pak je een cadeau uit het midden, tot alles verdeeld is.<br>"
              "<b>Ronde 2:</b> gooi weer om de beurt. Bij een 1 of 6 trek je een kaart en voer je hem uit.<br>"
              "Is de tijd op? Dan houdt iedereen wat er voor zich ligt."),
    dict(cat="reactie", title="Spelregels", art="⚡", sub="Reacties", trigger=None, rules=True,
         text="Reacties bewaar je dicht voor je. Je mag er <b>max. 3</b> hebben.<br>"
              "Speel een reactie alleen bij de trigger op de kaart; daarna gaat hij weg.<br>"
              "Op een reactie mag je weer reageren. De laatst gespeelde kaart gaat eerst."),
]


def card_html(c, num, footer=None):
    cat = CATS[c["cat"]]
    typeline = cat["label"] + (f" — {html.escape(c['sub'])}" if c["sub"] else "")
    trig = f"<div class='trigger'><b>Wanneer:</b> {c['trigger']}</div>" if c.get("trigger") else ""
    if footer is None:
        footer = "Kerst Dobbelspel" + (f" · {num}/{TOTAL}" if num else "")
    return f"""
<div class="card cat-{c['cat']}" style="--c:{cat['color']};--l:{cat['light']}">
  <div class="frame">
    <div class="titlebar"><span class="name">{html.escape(c['title'])}</span><span class="pip">{cat['icon']}</span></div>
    <div class="art"><span>{c['art']}</span></div>
    <div class="typeline">{typeline}</div>
    <div class="textbox"><div class="fit">{trig}<div class="effect">{c['text']}</div></div></div>
    <div class="footer">{footer}</div>
  </div>
</div>"""


all_cards = [card_html(c, i + 1) for i, c in enumerate(cards)] + [card_html(r, None) for r in rules]
PER = 8
sheets = ["<section class='sheet'>" + "".join(all_cards[i:i + PER]) + "</section>"
          for i in range(0, len(all_cards), PER)]

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700&family=Crimson+Text:ital,wght@0,400;0,700;1,400&display=swap');
@page { size: A4 landscape; margin: 0; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
html, body { margin: 0; background: #fff; }
.sheet { width: 297mm; height: 210mm; display: grid; grid-template-columns: repeat(4, 63mm);
  grid-template-rows: repeat(2, 88mm); column-gap: 8mm; row-gap: 10mm; justify-content: center; align-content: center;
  page-break-after: always; break-after: page; }
.sheet:last-child { page-break-after: auto; break-after: auto; }
.card { width: 63mm; height: 88mm; background: #151515; border-radius: 3mm; padding: 2.6mm; outline: 0.2mm dashed #bbb; outline-offset: 1.2mm; }
.frame { height: 100%; border-radius: 1.6mm; padding: 1.6mm; display: flex; flex-direction: column; gap: 1.2mm;
  background: linear-gradient(160deg, var(--l), var(--c) 55%, var(--l)); position: relative; overflow: hidden; }
.frame::before { content: "❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆"; position: absolute; inset: 0; font-size: 7pt; color: rgba(255,255,255,.18);
  letter-spacing: 3mm; line-height: 9mm; word-spacing: 2mm; white-space: normal; padding: 1mm; pointer-events: none; }
.titlebar, .typeline { position: relative; background: linear-gradient(#fbf6ea, #e6dcc4); border: 0.35mm solid #3b2f22;
  border-radius: 1.4mm; padding: 0.6mm 1.8mm; display: flex; justify-content: space-between; align-items: center;
  box-shadow: 0 0.3mm 0.6mm rgba(0,0,0,.35); }
.name { font-family: 'Cinzel', Georgia, serif; font-weight: 700; font-size: 9pt; color: #1b1b1b; white-space: nowrap; overflow: hidden; flex: 1; min-width: 0; }
.pip { width: 4.6mm; height: 4.6mm; border-radius: 50%; background: var(--c); color: #fff; font-size: 7pt;
  display: flex; align-items: center; justify-content: center; border: 0.3mm solid #222; flex: none; }
.cat-iedereen .pip { color: #222; }
.art { position: relative; height: 29mm; border: 0.4mm solid #3b2f22; border-radius: 0.8mm; display: flex; align-items: center;
  justify-content: center; overflow: hidden;
  background: radial-gradient(circle at 30% 25%, rgba(255,255,255,.55), transparent 40%),
              radial-gradient(circle at 70% 80%, #0d3b22, transparent 60%),
              linear-gradient(135deg, #0f4d2b, #7a1418); }
.art::after { content: "✦  ·  ❄  ·  ✦  ·  ❄  ·  ✦"; position: absolute; top: 1mm; left: 0; right: 0; text-align: center;
  color: rgba(255,255,255,.7); font-size: 6pt; letter-spacing: 0.5mm; }
.art span { font-size: 40pt; filter: drop-shadow(0 1mm 1mm rgba(0,0,0,.5)); line-height: 1; }
.bigtxt { font-family: 'Cinzel', Georgia, serif; font-size: 34pt; color: #fff; text-shadow: 0 0 2mm #d4af37, 0 0.5mm 1mm #000; }
.typeline { font-family: 'Cinzel', Georgia, serif; font-weight: 700; font-size: 6.8pt; color: #2a2a2a; }
.textbox { position: relative; flex: 1; min-height: 0; background: #fbf7ee; border: 0.35mm solid #3b2f22; border-radius: 0.8mm;
  padding: 1.4mm 1.8mm; overflow: hidden; display: flex; align-items: center; }
.fit { width: 100%; font-family: 'Crimson Text', Georgia, serif; font-size: 10pt; line-height: 1.18; color: #1b1b1b; }
.trigger { font-style: italic; border-bottom: 0.25mm solid #d6c9a8; padding-bottom: 0.8mm; margin-bottom: 0.8mm; }
.trigger b { font-style: normal; color: var(--c); }
.roll { display: flex; gap: 1.2mm; align-items: baseline; margin-top: 0.8mm; }
.roll span { flex: none; font-weight: 700; font-size: .85em; color: #fff; border-radius: 0.8mm; padding: 0 1mm; }
.roll.lo span { background: #a3161a; } .roll.hi span { background: #1f6b34; }
.note { font-style: italic; font-size: .82em; margin-top: 1mm; color: #555; }
.footer { position: relative; text-align: center; font-family: 'Cinzel', Georgia, serif; font-size: 5pt; color: #fff;
  text-shadow: 0 0 1mm #000; margin-top: -0.4mm; }
.cat-gok .frame::before { color: rgba(212,175,55,.25); }
"""

JS = """
function fitAll(){
  document.querySelectorAll('.textbox').forEach(box=>{
    const f=box.querySelector('.fit'); let s=10.5; f.style.fontSize=s+'pt';
    while(f.scrollHeight>box.clientHeight-4 && s>5.5){ s-=0.25; f.style.fontSize=s+'pt'; }
  });
  document.querySelectorAll('.name').forEach(n=>{
    let s=9; n.style.fontSize=s+'pt';
    while(n.scrollWidth>n.clientWidth && s>5.5){ s-=0.25; n.style.fontSize=s+'pt'; }
  });
  document.body.dataset.ready='1';
}
document.fonts.ready.then(fitAll);
"""

out = f"""<!doctype html>
<html lang="nl"><head><meta charset="utf-8"><title>Kerst Dobbelspel kaarten</title>
<style>{CSS}</style></head><body>
{''.join(sheets)}
<script>{JS}</script>
</body></html>"""

Path(__file__).with_name("kaarten.html").write_text(out, encoding="utf-8")
print(f"{TOTAL} kaarten + {len(rules)} spelregelkaarten op {len(sheets)} vellen")


# ================= Overzichtspagina (index.html) voor bespreking, mobielvriendelijk =================
import re
uniq = {}
for c in cards:
    k = (c["cat"], c["title"], c["sub"], c["text"], c["trigger"])
    if k in uniq:
        uniq[k]["n"] += 1
    else:
        uniq[k] = dict(c, n=1)
uniq = list(uniq.values())


def plain(t):
    return re.sub(r"<[^>]+>", " ", t or "")


counts = {}
for c in cards:
    counts[c["cat"]] = counts.get(c["cat"], 0) + 1

chips = [f"<button class='chip on' data-f='alle'>Alle <b>{TOTAL}</b></button>"] + [
    f"<button class='chip' data-f='{k}' style='--c:{v['color']};--l:{v['light']}'><i></i>{v['label'] if k != 'bordspel' else 'Bordspel'} <b>{counts[k]}</b></button>"
    for k, v in CATS.items()]

items = []
for i, c in enumerate(uniq):
    search = html.escape(" ".join([c["title"], c["sub"], plain(c["trigger"]), plain(c["text"]), CATS[c["cat"]]["label"]]).lower(), quote=True)
    items.append(f"""<button class="item" data-cat="{c['cat']}" data-i="{i}" data-search="{search}">
  <div class="cw">{card_html(c, None, footer="Kerst Dobbelspel")}</div>
  <span class="cnt">×{c['n']}</span></button>""")

rules_html = """
<details class="rules"><summary>📜 Spelregels</summary>
<ol>
<li><b>Ronde 1:</b> gooi om de beurt. Bij een 1 of 6 pak je een cadeau uit het midden, tot alles verdeeld is.</li>
<li><b>Ronde 2:</b> gooi weer om de beurt. Bij een 1 of 6 trek je een kaart en voer je hem uit.</li>
<li>Is de tijd op? Dan houdt iedereen wat er voor zich ligt.</li>
</ol>
<p><b>Reacties</b> (paars) bewaar je dicht voor je, maximaal 3 tegelijk. Je speelt ze alleen bij de trigger op de kaart; daarna gaan ze weg. Op een reactie mag je weer reageren: de laatst gespeelde kaart gaat eerst.</p>
<p><b>Alles of Niets</b>: durf je de gok niet aan? Geef de kaart aan iemand anders, die gooit dan voor zichzelf.</p>
</details>"""

summary_rows = "".join(
    f"<tr><td><i style='--c:{v['color']}'></i>{v['label'] if k != 'bordspel' else 'Bordspel-actie'}</td><td>{counts[k]}</td></tr>"
    for k, v in CATS.items())

IDX_CSS = CSS.replace("html, body { margin: 0; background: #fff; }", "") + r"""
:root { --bg:#0f1316; --panel:#1a2026; --line:#2c353d; --txt:#e9ecef; --mut:#9aa6b0; --acc:#d4af37; --z:1; }
html, body { margin:0; background:var(--bg); color:var(--txt); font-family: system-ui, -apple-system, 'Segoe UI', sans-serif; }
body { padding: 0 16px 48px; max-width: 1100px; margin: 0 auto; }
header { padding: 22px 0 8px; }
h1 { font-family:'Cinzel', Georgia, serif; font-size: 26px; margin: 0; color: var(--acc); }
.sub { color: var(--mut); margin: 4px 0 0; font-size: 14px; }
.links { display:flex; gap:8px; flex-wrap:wrap; margin-top:12px; }
.links a { color: var(--txt); text-decoration:none; background:var(--panel); border:1px solid var(--line); padding:8px 12px; border-radius:10px; font-size:14px; }
.rules, .sum { background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:10px 14px; margin-top:14px; font-size:15px; line-height:1.45; }
.rules summary, .sum summary { cursor:pointer; font-weight:600; }
.rules ol { padding-left: 20px; }
.sum table { width:100%; border-collapse:collapse; margin-top:8px; }
.sum td { padding:5px 0; border-bottom:1px solid var(--line); } .sum td:last-child { text-align:right; font-variant-numeric: tabular-nums; }
.sum tr:last-child td { border:0; font-weight:700; }
.sum i, .chip i { display:inline-block; width:10px; height:10px; border-radius:50%; background:var(--c); margin-right:8px; border:1px solid #fff4; }
.controls { position: sticky; top: 0; z-index: 5; background: var(--bg); padding: 12px 0 10px; margin-top: 6px; }
.search { width:100%; box-sizing:border-box; font-size:16px; padding:10px 12px; border-radius:10px; border:1px solid var(--line); background:var(--panel); color:var(--txt); }
.chips { display:flex; gap:6px; overflow-x:auto; padding-top:10px; scrollbar-width:none; }
.chips::-webkit-scrollbar { display:none; }
.chip { flex:none; font:inherit; font-size:14px; color:var(--txt); background:var(--panel); border:1px solid var(--line); border-radius:999px; padding:6px 12px; cursor:pointer; }
.chip b { color: var(--mut); font-weight:600; margin-left:4px; }
.chip.on { border-color: var(--acc); background:#2a2614; }
.grid { display:grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 14px 12px; }
.item { all: unset; cursor:pointer; position:relative; display:flex; justify-content:center; }
.item .cw { width: calc(63mm * var(--z)); height: calc(88mm * var(--z)); }
.item .card { zoom: var(--z); outline: none; box-shadow: 0 4px 14px #0008; }
.cnt { position:absolute; top:-6px; right:-4px; background:var(--acc); color:#1a1400; font-weight:800; font-size:13px; border-radius:999px; padding:2px 8px; box-shadow:0 2px 6px #0009; }
.item[hidden] { display: none; }
.item:focus-visible { outline: 2px solid var(--acc); outline-offset: 4px; border-radius: 12px; }
.empty { color: var(--mut); text-align:center; padding: 30px 0; display:none; }
.modal { position:fixed; inset:0; background:#000d; display:none; flex-direction:column; align-items:center; justify-content:center; z-index:20; padding:16px; box-sizing:border-box; }
.modal.open { display:flex; }
.modal .big .card { outline:none; box-shadow: 0 10px 40px #000; }
.modal .info { max-width: 420px; width:100%; margin-top:12px; color:var(--txt); font-size:15px; line-height:1.45; text-align:center; }
.modal .info .n { color:var(--acc); font-weight:700; }
.nav { display:flex; gap:10px; margin-top:12px; }
.nav button { font:inherit; font-size:15px; color:var(--txt); background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:10px 16px; cursor:pointer; min-width:48px; }
.close { position:absolute; top:10px; right:12px; }
"""

IDX_JS = JS + r"""
const items=[...document.querySelectorAll('.item')];
const grid=document.querySelector('.grid');
function sizeCards(){
  const w=grid.clientWidth, gap=12;
  const cols=Math.max(2, Math.floor((w+gap)/(Math.min(260, Math.max(150, w/2-gap))+gap)));
  const cw=Math.min(260,(w-gap*(cols-1))/cols);
  document.documentElement.style.setProperty('--z',(cw/238.1).toFixed(3));
}
sizeCards(); addEventListener('resize',()=>{sizeCards();});
let filt='alle', q='';
function apply(){
  let shown=0;
  items.forEach(it=>{const ok=(filt==='alle'||it.dataset.cat===filt)&&(!q||it.dataset.search.includes(q)); it.hidden=!ok; if(ok)shown++;});
  document.querySelector('.empty').style.display=shown?'none':'block';
}
document.querySelectorAll('.chip').forEach(ch=>ch.onclick=()=>{
  document.querySelectorAll('.chip').forEach(x=>x.classList.remove('on')); ch.classList.add('on'); filt=ch.dataset.f; apply();});
document.querySelector('.search').oninput=e=>{q=e.target.value.trim().toLowerCase(); apply();};
const modal=document.querySelector('.modal'), big=modal.querySelector('.big'), info=modal.querySelector('.info');
let cur=-1;
function visible(){return items.filter(i=>!i.hidden);}
function show(it){
  cur=visible().indexOf(it);
  big.innerHTML=it.querySelector('.cw').innerHTML;
  const c=big.querySelector('.card');
  const z=Math.min((innerWidth-32)/238.1,(innerHeight-170)/332.6,2.2);
  c.style.zoom=z.toFixed(3);
  info.innerHTML='<span class="n">'+it.querySelector('.cnt').textContent+'</span> in het spel';
  modal.classList.add('open'); document.body.style.overflow='hidden';
  requestAnimationFrame(fitAll);
}
function step(d){const v=visible(); if(!v.length)return; show(v[(cur+d+v.length)%v.length]);}
function hide(){modal.classList.remove('open'); document.body.style.overflow='';}
items.forEach(it=>it.onclick=()=>show(it));
modal.querySelector('.prev').onclick=e=>{e.stopPropagation();step(-1);};
modal.querySelector('.next').onclick=e=>{e.stopPropagation();step(1);};
modal.querySelector('.close').onclick=hide;
modal.onclick=e=>{if(e.target===modal)hide();};
addEventListener('keydown',e=>{if(!modal.classList.contains('open'))return; if(e.key==='Escape')hide(); if(e.key==='ArrowLeft')step(-1); if(e.key==='ArrowRight')step(1);});
let sx=null; modal.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;},{passive:true});
modal.addEventListener('touchend',e=>{if(sx===null)return; const dx=e.changedTouches[0].clientX-sx; if(Math.abs(dx)>50)step(dx<0?1:-1); sx=null;});
"""

idx = f"""<!doctype html>
<html lang="nl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>Kerst Dobbelspel</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🎲</text></svg>">
<style>{IDX_CSS}</style></head><body>
<header>
  <h1>🎄 Kerst Dobbelspel</h1>
  <p class="sub">{TOTAL} kaarten · {len(uniq)} verschillende · tik op een kaart om hem groot te zien</p>
  <div class="links"><a href="kaarten.pdf">⬇️ PDF om te printen</a><a href="kaarten.html">🖨️ Printversie</a></div>
</header>
{rules_html}
<details class="sum"><summary>📊 Verdeling van de {TOTAL} kaarten</summary>
<table>{summary_rows}<tr><td>Totaal</td><td>{TOTAL}</td></tr></table></details>
<div class="controls">
  <input class="search" type="search" placeholder="Zoek een kaart…" aria-label="Zoek een kaart">
  <div class="chips">{''.join(chips)}</div>
</div>
<main class="grid">{''.join(items)}</main>
<p class="empty">Geen kaarten gevonden.</p>
<div class="modal" role="dialog" aria-modal="true">
  <div class="nav close"><button aria-label="Sluiten">✕</button></div>
  <div class="big"></div>
  <div class="info"></div>
  <div class="nav"><button class="prev" aria-label="Vorige">←</button><button class="next" aria-label="Volgende">→</button></div>
</div>
<script>{IDX_JS}</script>
</body></html>"""
Path(__file__).with_name("index.html").write_text(idx, encoding="utf-8")
print(f"index.html: {len(uniq)} unieke kaarten")
