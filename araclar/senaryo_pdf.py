"""Senaryo PDF'ini üretir: python3 araclar/senaryo_pdf.py  ->  docs/senaryo.pdf"""
import os, re, subprocess, sys, datetime
import markdown

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cizimler as C
from inceleme import MADDELER

def oku(ad):
    return open(os.path.join(KOK, "docs", ad), encoding="utf-8").read()

def bolumlere_ayir(md):
    """'## ' başlıklarına göre {başlık: içerik} sözlüğü (sıralı liste)."""
    parcalar = re.split(r"(?m)^## ", md)
    out = []
    for p in parcalar[1:]:
        baslik, _, govde = p.partition("\n")
        out.append((baslik.strip(), govde.strip().rstrip("-").strip()))
    return out

def md2html(t):
    return markdown.markdown(t, extensions=["tables", "sane_lists"])

hikaye = bolumlere_ayir(oku("hikaye.md"))
sahneler = bolumlere_ayir(oku("ara-sahneler.md"))
H = dict(hikaye)
S = dict(sahneler)

def bul(sozluk, onek):
    for k, v in sozluk.items():
        if k.startswith(onek):
            return k, v
    return None, None

SEV_RENK = {"Kritik": "#b91c1c", "Önemli": "#c2410c", "Küçük": "#2563eb", "Karar": "#7c3aed"}

def madde_kutusu(m):
    r = SEV_RENK[m["seviye"]]
    return (f'<div class="madde" style="border-left-color:{r}">'
            f'<div class="mbas"><span class="kod" style="background:{r}">{m["id"]}</span>'
            f'<span class="sev" style="color:{r}">{m["seviye"]}</span> {m["baslik"]}</div>'
            f'<div class="mac">{m["aciklama"]}</div>'
            f'<div class="mon"><b>Öneri:</b> {m["oneri"]}</div>'
            f'<div class="notyeri">Notum: ..........................................................................................</div></div>')

def bolum_maddeleri(b):
    ms = [m for m in MADDELER if m["bolum"] == b]
    if not ms:
        return ""
    return '<div class="dkutu"><h4>⚠ Bu bölümde düzeltilecekler</h4>' + "".join(madde_kutusu(m) for m in ms) + "</div>"

def not_sayfasi(baslik):
    satirlar = "".join('<div class="cizgi"></div>' for _ in range(26))
    return f'<section class="notlar"><h3>Notlar — {baslik}</h3>{satirlar}</section>'

parca = []
tarih = datetime.date.today().strftime("%d.%m.%Y")

# Kapak
parca.append(f'''<section class="kapak">
<div class="kus">
<svg viewBox="0 0 200 120" width="260"><path d="M10,70 C60,40 90,40 110,60 C130,30 170,20 195,10 C170,40 150,55 130,70 C160,75 180,95 190,115 C160,95 135,85 110,80 C90,95 50,95 10,70 Z" fill="#1f2a44"/><circle cx="118" cy="62" r="3" fill="#fde68a"/></svg>
</div>
<h1>KIRLANGIÇ</h1>
<div class="alt">Senaryo — Bölüm Bölüm</div>
<div class="alt2">Bölüm 0–7 · Ara sahneler · Çizimler · Düzeltilecek yerler</div>
<div class="tarih">Taslak · {tarih}</div>
</section>''')

# İçindekiler
ic = ["Nasıl okunur", "Akıl haritası", "Rota haritası", "Zaman çizelgesi", "Geliştirme bağımlılıkları",
      "Us'un duygusal yayı", "Düzeltilecek yerler (özet)", "Dünya ve karakterler",
      "Bölüm 0 — Garaj", "Bölüm 1 — Ay", "Bölüm 2 — Mars", "Bölüm 3 — Venüs", "Bölüm 4 — Psyche",
      "Bölüm 5 — Merkür", "Bölüm 6 — Dış Gezegenler", "Bölüm 7 — Jüpiter", "Bölüm 8+ — Yıldızlararası",
      "Ek: Gerçek mi, kurgu mu?"]
parca.append('<section><h2>İçindekiler</h2><ol class="ic">' + "".join(f"<li>{x}</li>" for x in ic) + "</ol>"
             '<h2>Nasıl okunur</h2><p>Her bölümde önce <b>hikâye</b> (akış, görevler, nesneler), sonra o bölümün <b>ara sahneleri</b> yer alır. '
             'Düzeltilmesi gereken yerler <span style="color:#b91c1c"><b>⚠ D-kodlarıyla</b></span> işaretlidir ve her bölümün başında toplanmıştır; '
             'yanlarında el ile not almak için boşluk vardır. Her bölümün sonunda boş bir <b>not sayfası</b> bulunur. '
             'Sağ kenar boşluğu bilerek geniş bırakıldı.</p>'
             '<table class="lejant"><tr>' + "".join(f'<td><span class="kod" style="background:{r}">{s}</span></td>' for s, r in SEV_RENK.items()) +
             '</tr><tr><td>Çelişki; mutlaka düzeltilmeli</td><td>Mantık veya bilim sorunu</td><td>Küçük düzeltme</td><td>Sizin kararınız gerekiyor</td></tr></table></section>')

# Çizimler
parca.append(f'<section class="cizim"><h2>Akıl Haritası</h2>{C.akil_haritasi()}</section>')
parca.append(f'<section class="cizim"><h2>Rota Haritası</h2><p>Kırlangıç\'ın rotası (ölçeksiz). Numaralar yolculuk sırasıdır. <span style="color:#b91c1c">Dikkat: 4 → 5 adımında rota içe geri dönüyor (bkz. D04).</span></p>{C.rota()}'
             f'<h2>Zaman Çizelgesi</h2>{C.zaman()}</section>')
parca.append(f'<section class="cizim"><h2>Geliştirme Bağımlılıkları</h2><p>Jüpiter\'e girebilmek için üç geliştirme gerekir.</p>{C.bagimlilik()}'
             f'<h2>Us\'un Duygusal Yayı</h2><p>Bölümler boyunca Us\'un gelişme isteğiyle sınırları arasındaki gerilim.</p>{C.us_yayi()}</section>')

# Düzeltilecekler özeti
satir = "".join(f'<tr><td><span class="kod" style="background:{SEV_RENK[m["seviye"]]}">{m["id"]}</span></td>'
                f'<td>{"Genel" if m["bolum"]=="G" else "B"+str(m["bolum"])}</td><td style="color:{SEV_RENK[m["seviye"]]}"><b>{m["seviye"]}</b></td>'
                f'<td>{m["baslik"]}</td><td class="kutucuk">☐</td></tr>' for m in MADDELER)
sayim = {s: sum(1 for m in MADDELER if m["seviye"] == s) for s in SEV_RENK}
parca.append('<section><h2>Düzeltilecek Yerler — Özet</h2>'
             f'<p>Toplam <b>{len(MADDELER)}</b> madde: ' + ", ".join(f'{v} {k}' for k, v in sayim.items()) + '. '
             'Ayrıntılar ilgili bölümün başında.</p>'
             f'<table class="ozet"><tr><th>Kod</th><th>Yer</th><th>Seviye</th><th>Konu</th><th>Tamam</th></tr>{satir}</table>'
             '<h3>Genel maddeler</h3>' + "".join(madde_kutusu(m) for m in MADDELER if m["bolum"] == "G") + '</section>')

# Dünya ve karakterler
dunya = ""
for k in ["Bilimsel Zaman Çizelgesi", "Kahraman", "Marslılar: Veyari", "Büyük Patlama: Ne Oldu?"]:
    dunya += f"<h3>{k}</h3>" + md2html(H[k])
parca.append(f'<section><h2>Dünya ve Karakterler</h2>{dunya}</section>')
parca.append(not_sayfasi("Dünya ve karakterler"))

# Bölümler
sahne_format = S.get("Sahne Formatı", "")
liste_baslik, liste = bul(S, "Diğer Bölümler")
for b in range(0, 8):
    hb, hv = bul(H, f"Bölüm {b}:")
    sb, sv = bul(S, f"Bölüm {b}:")
    html = f'<section class="bolum"><div class="bno">BÖLÜM {b}</div><h2>{hb.split(": ",1)[1]}</h2>'
    html += bolum_maddeleri(b)
    if b == 7:
        html += f'<div class="cizim"><h3>Karakutu kayıtlarının yapısı</h3>{C.kayit_perdeleri()}</div>'
    html += '<h3 class="kisim">Hikâye</h3>' + md2html(hv)
    html += '<h3 class="kisim">Ara Sahneler</h3>'
    if sv:
        html += md2html(sv)
    else:
        satirlar = [l for l in liste.splitlines() if re.match(rf"^\| A{b}\.", l)]
        html += '<p class="eksik">⚠ Bu bölümün ara sahneleri henüz yazılmadı. Planlanan sahneler:</p>'
        html += md2html("| Kod | Bölüm | Ad | Tetikleyici |\n|---|---|---|---|\n" + "\n".join(satirlar))
    html += "</section>"
    parca.append(html)
    parca.append(not_sayfasi(f"Bölüm {b}"))

hb, hv = bul(H, "Bölüm 8")
parca.append(f'<section class="bolum"><div class="bno">BÖLÜM 8+</div><h2>{hb.split(": ",1)[-1]}</h2>{bolum_maddeleri(8)}{md2html(hv)}</section>')
parca.append(f'<section><h2>Ek: Gerçek mi, Kurgu mu?</h2>{md2html(H["Gerçek mi, Kurgu mu?"])}'
             f'<h2>Ek: Sahne Formatı</h2>{md2html(sahne_format)}</section>')
parca.append(not_sayfasi("Genel"))

CSS = """
@page { size: A4; }
body { font-family: 'DejaVu Serif', serif; font-size: 10.5pt; color:#1f2a44; line-height:1.45; }
h1,h2,h3,h4,.bno,.kod,.sev,table { font-family: 'DejaVu Sans', sans-serif; }
section { page-break-after: always; }
h2 { font-size: 18pt; border-bottom: 3px solid #c2410c; padding-bottom: 4px; margin-top: 0; }
h3 { font-size: 13pt; color:#c2410c; margin-top: 18px; }
h3.kisim { background:#1f2a44; color:#fff; padding:6px 10px; border-radius:4px; font-size:12pt; margin-top:22px;}
h4 { margin: 4px 0 8px; }
.bno { color:#c2410c; font-weight:bold; letter-spacing:3px; font-size:11pt; }
blockquote { margin: 8px 0 8px 6px; padding: 4px 12px; border-left: 3px solid #93c5fd; background:#f8fafc; }
blockquote blockquote { border-left-color:#c2410c; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; margin: 8px 0; page-break-inside: auto; }
th, td { border: 1px solid #d1d5db; padding: 4px 6px; vertical-align: top; }
th { background: #eef2ff; }
tr { page-break-inside: avoid; }
.kapak { text-align:center; padding-top: 70mm; }
.kapak h1 { font-size: 46pt; letter-spacing: 10px; margin: 20px 0 6px; }
.kapak .alt { font-size: 16pt; } .kapak .alt2 { color:#6b7280; margin-top:8px;} .kapak .tarih{margin-top:60mm;color:#6b7280}
.cizim svg { width: 100%; height: auto; margin: 4px 0 14px; }
.dkutu { border: 2px dashed #b91c1c; border-radius: 8px; padding: 8px 10px; background:#fff7f7; margin: 10px 0 16px; }
.madde { border-left: 5px solid; padding: 6px 10px; margin: 8px 0; background:#fff; page-break-inside: avoid; }
.mbas { font-family:'DejaVu Sans',sans-serif; font-weight:bold; font-size:10pt; }
.kod { color:#fff; border-radius:4px; padding:1px 6px; font-size:9pt; font-weight:bold; margin-right:6px; }
.sev { font-size:9pt; margin-right:6px; }
.mac { margin-top:3px; } .mon { margin-top:3px; color:#065f46; }
.notyeri { color:#9ca3af; margin-top:6px; font-size:9pt; }
.ozet td.kutucuk { text-align:center; font-size: 13pt; }
.notlar .cizgi { border-bottom: 1px solid #cbd5e1; height: 8.6mm; }
.eksik { color:#b91c1c; font-weight:bold; }
.ic li { margin: 3px 0; }
.lejant td { text-align:center; border:none; font-size:9pt;}
"""

html = f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Kırlangıç — Senaryo</title><style>{CSS}</style></head><body>{"".join(parca)}</body></html>'
cikis_html = os.path.join(KOK, "docs", "senaryo.html")
open(cikis_html, "w", encoding="utf-8").write(html)

js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://{cikis_html}');
  await p.pdf({{ path: '{os.path.join(KOK, "docs", "senaryo.pdf")}', format: 'A4', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888">Kırlangıç — Senaryo taslağı · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
    margin: {{ top: '18mm', bottom: '18mm', left: '18mm', right: '38mm' }} }});
  await b.close();
}})();
"""
subprocess.run(["node", "-e", js], check=True)
print("tamam:", os.path.join(KOK, "docs", "senaryo.pdf"))
