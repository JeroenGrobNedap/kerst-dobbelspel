#!/usr/bin/env python3
"""Leest kaarten.json en genereert kaarten.html (printbare kerst-dobbelspelkaarten, MTG-formaat, 2x4 per A4 liggend) en index.html (mobiel overzicht)."""
import html
from pathlib import Path

import json

DATA = json.loads((Path(__file__).with_name("kaarten.json")).read_text(encoding="utf-8"))
CATS = {k: {"label": v["naam"], "color": v["kleur"], "light": v["lichte_kleur"], "icon": v["icoon"]}
        for k, v in DATA["categorieen"].items()}

cards = []
for k in DATA["kaarten"]:
    for _ in range(k["aantal"]):
        cards.append(dict(cat=k["categorie"], title=k["titel"], art=k["plaatje"], text=k["tekst"],
                          sub=k.get("subtype") or "", trigger=k.get("trigger")))

TOTAL = len(cards)

# ---------- Spelregelkaarten (vullen lege plekken op laatste vel) ----------
rules = [
    dict(cat="iedereen", title="Spelregels", art="📜", sub="Hoe speel je?", trigger=None, rules=True,
         text="<b>Ronde 1:</b> gooi om de beurt. Bij een 1 of 6 pak je een cadeau uit het midden, tot alles verdeeld is.<br>"
              "<b>Ronde 2:</b> gooi weer om de beurt. Bij een 1 of 6 trek je een kaart en voer je hem uit.<br>"
              "Is de tijd op? Dan houdt iedereen wat er voor zich ligt."),
    dict(cat="reactie", title="Spelregels", art="⚡", sub="Reacties", trigger=None, rules=True,
         text="Een reactie voer je niet meteen uit: je <b>bewaart</b> hem dicht voor je (max. 3).<br>"
              "Gebeurt wat er achter <i>Speel als</i> staat? Dan mag je hem spelen. Daarna gaat hij weg.<br>"
              "Op een reactie mag je weer reageren. De laatst gespeelde kaart gaat eerst."),
]


def card_html(c, num, footer=None):
    cat = CATS[c["cat"]]
    typeline = cat["label"] + (f" — {html.escape(c['sub'])}" if c["sub"] else "")
    trig = f"<div class='trigger'><span class='keep'>Bewaar</span> Speel als {c['trigger']}</div>" if c.get("trigger") else ""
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
.trigger .keep { font-style: normal; font-weight: 700; font-size: .78em; color: #fff; background: var(--c); border-radius: 0.8mm; padding: 0 1mm; margin-right: 0.6mm; text-transform: uppercase; letter-spacing: .03em; }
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
<p><b>Reacties</b> (paars) voer je niet meteen uit. Je <b>bewaart</b> ze dicht voor je, maximaal 3 tegelijk. Gebeurt wat er achter <i>Speel als</i> op de kaart staat? Dan mag je hem spelen, ook als je niet aan de beurt bent. Daarna gaat hij weg. Op een reactie mag je weer reageren: de laatst gespeelde kaart gaat eerst.</p>
<p><b>Alles of Niets</b>: durf je de gok niet aan? Geef de kaart aan iemand anders, die gooit dan voor zichzelf.</p>
</details>"""

summary_rows = "".join(
    f"<tr><td><i style='--c:{v['color']}'></i>{v['label'] if k != 'bordspel' else 'Bordspel-actie'}</td><td>{counts[k]}</td></tr>"
    for k, v in CATS.items())

IDX_CSS = CSS.replace("html, body { margin: 0; background: #fff; }", "") + r"""
:root { --bg:#0f1316; --panel:#1a2026; --line:#2c353d; --txt:#e9ecef; --mut:#9aa6b0; --acc:#d4af37; --z:1; }
html, body { margin:0; background:var(--bg); color:var(--txt); font-family: system-ui, -apple-system, 'Segoe UI', sans-serif; }
body { padding: 0 16px 48px; max-width: 1100px; margin: 0 auto; }
header { padding: 28px 0 12px; }
h1 { font-family:'Cinzel', Georgia, serif; font-size: 26px; margin: 0; color: var(--acc); }
.sub { color: var(--mut); margin: 4px 0 0; font-size: 14px; }
.links { display:flex; gap:8px; flex-wrap:wrap; margin-top:12px; }
.links a { color: var(--txt); text-decoration:none; background:var(--panel); border:1px solid var(--line); padding:8px 12px; border-radius:10px; font-size:14px; }
.rules, .sum { background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:12px 16px; margin-top:16px; font-size:15px; line-height:1.45; }
.rules summary, .sum summary { cursor:pointer; font-weight:600; }
.rules ol { padding-left: 20px; }
.sum table { width:100%; border-collapse:collapse; margin-top:8px; }
.sum td { padding:5px 0; border-bottom:1px solid var(--line); } .sum td:last-child { text-align:right; font-variant-numeric: tabular-nums; }
.sum tr:last-child td { border:0; font-weight:700; }
.sum i, .chip i { display:inline-block; width:10px; height:10px; border-radius:50%; background:var(--c); margin-right:8px; border:1px solid #fff4; }
.controls { position: sticky; top: 0; z-index: 5; background: var(--bg); padding: 14px 0 14px; margin-top: 12px; margin-bottom: 14px; }
.search { width:100%; box-sizing:border-box; font-size:16px; padding:10px 12px; border-radius:10px; border:1px solid var(--line); background:var(--panel); color:var(--txt); }
.chips { display:flex; gap:6px; overflow-x:auto; padding-top:10px; scrollbar-width:none; }
.chips::-webkit-scrollbar { display:none; }
.chip { flex:none; font:inherit; font-size:14px; color:var(--txt); background:var(--panel); border:1px solid var(--line); border-radius:999px; padding:6px 12px; cursor:pointer; }
.chip b { color: var(--mut); font-weight:600; margin-left:4px; }
.chip.on { border-color: var(--acc); background:#2a2614; }
.grid { display:grid; grid-template-columns: repeat(2, 1fr); justify-content: center; gap: 32px 22px; padding-top: 8px; }
.item { all: unset; cursor:pointer; position:relative; display:flex; justify-content:center; }
.item .cw { position: relative; width: calc(63mm * var(--z)); height: calc(88mm * var(--z)); }
.item .card { position: absolute; top: 0; left: 0; transform: scale(var(--z)); transform-origin: 0 0; outline: none; box-shadow: 0 4px 14px #0008; }
.cnt { position:absolute; top:-10px; right:-6px; background:var(--acc); color:#1a1400; font-weight:800; font-size:13px; border-radius:999px; padding:2px 8px; box-shadow:0 2px 6px #0009; }
.item[hidden] { display: none; }
.item:focus-visible { outline: 2px solid var(--acc); outline-offset: 4px; border-radius: 12px; }
.empty { color: var(--mut); text-align:center; padding: 30px 0; display:none; }
.modal { position:fixed; inset:0; background:#000d; display:none; flex-direction:column; align-items:center; justify-content:center; z-index:20; padding:16px; box-sizing:border-box; }
.modal.open { display:flex; }
.modal .big { position: relative; flex: none; }
.modal .big .card { position: absolute; top: 0; left: 0; transform-origin: 0 0; outline:none; box-shadow: 0 10px 40px #000; }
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
  const w=grid.clientWidth, gap=22;
  const cols=Math.max(2, Math.floor((w+gap)/(200+gap)));
  const cw=Math.floor(Math.min(260,(w-gap*(cols-1))/cols));
  grid.style.gridTemplateColumns='repeat('+cols+', '+cw+'px)';
  document.documentElement.style.setProperty('--z',(cw/238.1).toFixed(4));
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
  c.style.transform='scale('+z.toFixed(3)+')'; big.style.width=(238.1*z)+'px'; big.style.height=(332.6*z)+'px';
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
