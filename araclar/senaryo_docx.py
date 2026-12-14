"""Güneş Sistemi senaryosunu (Bölüm 0–7) not kutularıyla Word'e döker.
Kullanım: python3 araclar/senaryo_docx.py  ->  docs/senaryo-gunes-sistemi.docx"""
import os, re, sys, subprocess, tempfile, zipfile, shutil, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inceleme import MADDELER

def oku(ad):
    return open(os.path.join(KOK, "docs", ad), encoding="utf-8").read()

def ayir(md, seviye="## "):
    parcalar = re.split(rf"(?m)^{re.escape(seviye)}", md)
    return [(p.partition("\n")[0].strip(), p.partition("\n")[2].strip()) for p in parcalar[1:]]

def temizle(t):
    t = re.sub(r"(?m)^---\s*$", "", t)
    # Liste içindeki alıntılardan önce boş satır gerekir, yoksa '>' düz metin olur
    satirlar, onceki = [], ""
    for l in t.splitlines():
        if l.lstrip().startswith(">") and onceki.strip() and not onceki.lstrip().startswith(">"):
            satirlar.append("")
        satirlar.append(l)
        onceki = l
    return "\n".join(satirlar).strip()

NOT = '\n\n::: {custom-style="Notlarım"}\n**✎ Notlarım:**\n\n\\ \n\n\\ \n\n\\ \n:::\n\n'

def alt_bolumlerle(govde, kaydir=1):
    """### ve #### başlıklarına böler; her parçanın arkasına not kutusu koyar.
    kaydir: başlık seviyesini kaç # azaltacağı."""
    out = []
    parcalar = re.split(r"(?m)^(#{3,4} .*)$", govde)
    giris = temizle(parcalar[0])
    if giris:
        out.append(giris + NOT)
    for i in range(1, len(parcalar), 2):
        baslik = parcalar[i]
        hashes = len(baslik) - len(baslik.lstrip("#"))
        baslik = "#" * (hashes - kaydir) + baslik[hashes:]
        icerik = temizle(parcalar[i + 1])
        out.append(f"{baslik}\n\n{icerik}{NOT}")
    return "\n\n".join(out)

H = dict(ayir(oku("hikaye.md")))
S = dict(ayir(oku("ara-sahneler.md")))
def bul(d, onek):
    for k, v in d.items():
        if k.startswith(onek):
            return k, v
    return None, None

md = []
md.append(f"""---
title: "KIRLANGIÇ — Güneş Sistemi Senaryosu"
subtitle: "Bölüm 0–7 · Hikâye ve ara sahneler · Not alanlı çalışma kopyası"
date: "{datetime.date.today().strftime('%d.%m.%Y')}"
lang: tr-TR
---

# Nasıl Kullanılır

Her kısmın altında gri bir **✎ Notlarım** kutusu var. Notlarınızı doğrudan kutunun içine yazın; kutu siz yazdıkça büyür.
Her bölümün başında, incelemede bulunan **düzeltilecek yerler** (D-kodları) listelenmiştir. Bir maddeyle ilgili notunuzu yazarken
kodunu belirtirseniz (ör. "D04: katılıyorum"), düzeltmeleri işlemek kolaylaşır.

Seviyeler: **Kritik** = çelişki · **Önemli** = mantık veya bilim sorunu · **Küçük** = küçük düzeltme · **Karar** = sizin kararınız gerekiyor.
{NOT}""")

# Dünya ve karakterler
md.append("# Dünya ve Karakterler\n")
for k in ["Bilimsel Zaman Çizelgesi", "Kahraman", "Marslılar: Veyari", "Büyük Patlama: Ne Oldu?", "Bölüm Haritası"]:
    md.append(f"## {k}\n\n" + alt_bolumlerle(H[k], kaydir=0))

def maddeler(b):
    ms = [m for m in MADDELER if m["bolum"] == b]
    if b == 0:
        ms = [m for m in MADDELER if m["bolum"] == "G"] + ms
    if not ms:
        return ""
    s = "## ⚠ Bu bölümde düzeltilecekler\n\n"
    if b == 0:
        s += "*Genel maddeler (tüm senaryoyu etkiler) de burada listelenmiştir.*\n\n"
    for m in ms:
        s += f"- **{m['id']} · {m['seviye']} · {m['baslik']}**  \n  {m['aciklama']}  \n  *Öneri:* {m['oneri']}\n"
    return s + NOT

liste = bul(S, "Diğer Bölümler")[1]
for b in range(0, 8):
    hb, hv = bul(H, f"Bölüm {b}:")
    md.append('```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n' + f"# {hb}\n\n" + maddeler(b))
    md.append("## Hikâye\n\n" + alt_bolumlerle(hv, kaydir=0))
    sb, sv = bul(S, f"Bölüm {b}:")
    md.append("## Ara Sahneler\n")
    if sv:
        md.append(alt_bolumlerle(sv, kaydir=0))
    else:
        satirlar = [l for l in liste.splitlines() if re.match(rf"^\| A{b}\.", l)]
        md.append("**⚠ Bu bölümün ara sahneleri henüz yazılmadı.** Planlanan sahneler:\n\n"
                  "| Kod | Bölüm | Ad | Tetikleyici |\n|---|---|---|---|\n" + "\n".join(satirlar) + NOT)

md.append("# Genel Notlar\n" + NOT + NOT)

tam = "\n\n".join(md)

gecici = tempfile.mkdtemp()
md_yol = os.path.join(gecici, "senaryo.md")
open(md_yol, "w", encoding="utf-8").write(tam)

# Referans belge: 'Notlarım' stili (gri zemin, çerçeve) + Türkçe
ref = os.path.join(gecici, "ref.docx")
subprocess.run(["pandoc", "-o", ref, "--print-default-data-file", "reference.docx"], check=True)
rd = os.path.join(gecici, "ref")
zipfile.ZipFile(ref).extractall(rd)
st = open(os.path.join(rd, "word", "styles.xml"), encoding="utf-8").read()
stil = ('<w:style w:type="paragraph" w:customStyle="1" w:styleId="Notlarm"><w:name w:val="Notlarım"/>'
        '<w:basedOn w:val="Normal"/><w:qFormat/><w:pPr>'
        '<w:pBdr><w:top w:val="single" w:sz="8" w:space="4" w:color="9CA3AF"/>'
        '<w:left w:val="single" w:sz="8" w:space="4" w:color="9CA3AF"/>'
        '<w:bottom w:val="single" w:sz="8" w:space="4" w:color="9CA3AF"/>'
        '<w:right w:val="single" w:sz="8" w:space="4" w:color="9CA3AF"/></w:pBdr>'
        '<w:shd w:val="clear" w:color="auto" w:fill="F3F4F6"/>'
        '<w:spacing w:before="0" w:after="0" w:line="360" w:lineRule="auto"/><w:ind w:left="113" w:right="113"/></w:pPr>'
        '<w:rPr><w:color w:val="374151"/></w:rPr></w:style>')
st = st.replace("</w:styles>", stil + "</w:styles>")
st = st.replace('w:lang w:val="en-US"', 'w:lang w:val="tr-TR"')
kenar = ('<w:tblBorders>' + "".join(f'<w:{k} w:val="single" w:sz="4" w:space="0" w:color="BFC5D2"/>'
         for k in ["top", "left", "bottom", "right", "insideH", "insideV"]) + '</w:tblBorders>')
st = st.replace('<w:tblPr>\n      <w:tblInd w:w="0" w:type="dxa" />', '<w:tblPr>\n      <w:tblInd w:w="0" w:type="dxa" />' + kenar, 1)
open(os.path.join(rd, "word", "styles.xml"), "w", encoding="utf-8").write(st)
os.remove(ref)
with zipfile.ZipFile(ref, "w", zipfile.ZIP_DEFLATED) as z:
    for kok, _, dosyalar in os.walk(rd):
        for d in dosyalar:
            tam_yol = os.path.join(kok, d)
            z.write(tam_yol, os.path.relpath(tam_yol, rd))

cikis = os.path.join(KOK, "docs", "senaryo-gunes-sistemi.docx")
subprocess.run(["pandoc", md_yol, "-f", "markdown", "-o", cikis, "--reference-doc", ref,
                "--toc", "--toc-depth=2", "-M", "toc-title=İçindekiler"], check=True)
shutil.rmtree(gecici)
print("tamam:", cikis)
