# Senaryo PDF'i için SVG çizimler.
import math

F = "font-family:'DejaVu Sans',sans-serif"
INK = "#1f2a44"
MUTED = "#6b7280"
ACC = "#c2410c"   # kırlangıç turuncusu
SKY = "#1d4ed8"
SOFT = "#eef2ff"


FS = 1.45


def _t(x, y, s, size=13, w="normal", fill=INK, anchor="middle"):
    return f'<text x="{x}" y="{y}" style="{F};font-size:{size*FS:.1f}px;font-weight:{w}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def akil_haritasi():
    W, H = 1000, 1240
    cx, cy = W / 2, H / 2
    dallar = [
        ("Karakterler", ["Kahraman (yalnız mühendis)", "Us / YAPUS", "Koruyan (gemi yapay zekâsı)", "Veyari (Marslılar)", "Kaptan · Mühendis · Genç Mürettebat"], "#1d4ed8"),
        ("Yerler", ["0 Dünya · 1 Ay · 2 Mars", "3 Venüs · 4 Psyche", "5 Merkür", "6 Satürn · Uranüs · Neptün", "7 Jüpiter · 8+ Yıldızlar"], "#047857"),
        ("Temalar", ["Ayna 1: Gezegenler ölür", "Ayna 2: Zihinler yoldan çıkar", "Gelişmek ≠ sormayı bırakmak", "Yalnızlık → dostluk"], "#b45309"),
        ("Eşsiz Nesneler", ["Ay Kristali", "Fısıldayan Küre", "Karakutu", "Uyuyan Gemi Kaplaması"], "#7c3aed"),
        ("Mekanikler", ["Garaj · entegrasyon yolu", "Başarısızlık yok", "Enerji bütçesi", "Us seviyeleri (1–7)"], "#be123c"),
        ("Gizemler", ["Gemiyi gönderen medeniyet", "Nihai gezegen", "Kahramanın motivasyonu ?", "Kristal gerilimi ?"], "#0e7490"),
    ]
    cw, satir = 400, 38
    konumlar = [(10, 40), (590, 40), (10, 470), (590, 470), (10, 900), (590, 900)]
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for (ad, yapraklar, renk), (x, y) in zip(dallar, konumlar):
        ch = 62 + len(yapraklar) * satir
        kx = x + cw if x < cx else x
        ky = y + ch / 2
        out.append(f'<path d="M{cx},{cy} C{(cx+kx)/2},{cy} {(cx+kx)/2},{ky} {kx},{ky}" stroke="{renk}" stroke-width="5" fill="none" opacity=".75"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="#fff" stroke="{renk}" stroke-width="3"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="48" rx="16" fill="{renk}"/>')
        out.append(f'<rect x="{x}" y="{y+30}" width="{cw}" height="18" fill="{renk}"/>')
        out.append(_t(x + cw / 2, y + 33, ad, 15, "bold", "#fff"))
        for j, yap in enumerate(yapraklar):
            yy = y + 48 + 30 + j * satir
            out.append(f'<circle cx="{x+22}" cy="{yy-6}" r="5" fill="{renk}"/>')
            out.append(_t(x + 36, yy, yap, 12, fill=INK, anchor="start"))
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="92" ry="70" fill="{INK}"/>')
    out.append(_t(cx, cy - 2, "KIRLANGIÇ", 15, "bold", "#fff"))
    out.append(_t(cx, cy + 26, "& Us", 13, "normal", "#fde68a"))
    out.append("</svg>")
    return "".join(out)


def rota():
    W, H = 1000, 600
    sx, sy = 120, 320
    gez = [  # ad, yarıçap, açı(derece), renk, bölüm etiketi
        ("Merkür", 70, 200, "#9ca3af", "5"),
        ("Venüs", 110, 140, "#f59e0b", "3"),
        ("Dünya", 155, 20, "#2563eb", "0"),
        ("Mars", 205, -30, "#dc2626", "2"),
        ("Psyche", 265, -78, "#78716c", "4"),
        ("Jüpiter", 360, 10, "#d97706", "7"),
        ("Satürn", 470, -25, "#ca8a04", "6a"),
        ("Uranüs", 590, 18, "#06b6d4", "6b"),
        ("Neptün", 700, -12, "#3b82f6", "6c"),
    ]
    pos = {}
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
           '<defs><marker id="ok" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker></defs>']
    out.append(f'<circle cx="{sx}" cy="{sy}" r="30" fill="#fbbf24"/>')
    out.append(_t(sx, sy + 5, "Güneş", 12, "bold"))
    for ad, r, deg, renk, b in gez:
        out.append(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="none" stroke="#d1d5db" stroke-dasharray="{"2 4" if ad=="Psyche" else "0"}"/>')
        a = math.radians(deg)
        x, y = sx + r * math.cos(a), sy + r * math.sin(a)
        pos[ad] = (x, y)
        rr = 13 if ad in ("Jüpiter", "Satürn") else 8
        out.append(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{renk}"/>')
        if ad == "Satürn":
            out.append(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="6" fill="none" stroke="{renk}" stroke-width="2"/>')
        out.append(_t(x, y - rr - 6, ad, 12, "bold"))
    # Ay
    dx, dy = pos["Dünya"]
    pos["Ay"] = (dx + 22, dy + 20)
    out.append(f'<circle cx="{dx+22}" cy="{dy+20}" r="4" fill="#6b7280"/>')
    out.append(_t(dx + 34, dy + 36, "Ay", 11))
    sira = ["Dünya", "Ay", "Mars", "Venüs", "Psyche", "Merkür", "Satürn", "Uranüs", "Neptün", "Jüpiter"]
    etik = ["", "1", "2", "3", "4", "5", "6", "6", "6", "7"]
    for i in range(len(sira) - 1):
        (x1, y1), (x2, y2) = pos[sira[i]], pos[sira[i + 1]]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = -(y2 - y1), (x2 - x1)
        L = math.hypot(nx, ny) or 1
        bend = 40 if i % 2 else -40
        qx, qy = mx + nx / L * bend, my + ny / L * bend
        out.append(f'<path d="M{x1},{y1} Q{qx},{qy} {x2},{y2}" stroke="{ACC}" stroke-width="2.2" fill="none" marker-end="url(#ok)" opacity=".85"/>')
        out.append(f'<circle cx="{qx*0.5+mx*0.5}" cy="{qy*0.5+my*0.5}" r="10" fill="#fff" stroke="{ACC}"/>')
        out.append(_t(qx * 0.5 + mx * 0.5, qy * 0.5 + my * 0.5 + 4, str(i + 1), 11, "bold", ACC))
    jx, jy = pos["Jüpiter"]
    out.append(f'<path d="M{jx+15},{jy+10} C{jx+200},{jy+200} {W-120},{H-40} {W-30},{H-60}" stroke="{SKY}" stroke-width="2.5" stroke-dasharray="7 5" fill="none" marker-end="url(#ok)"/>')
    out.append(_t(W - 190, H - 15, "Güneş Sistemi dışına (Bölüm 8+)", 13, "bold", SKY))
    out.append("</svg>")
    return "".join(out)


def zaman():
    W, H = 1060, 340
    olaylar = [
        (115, "4,5 milyar", "Güneş Sistemi oluşur"),
        (220, "4,1 milyar", "Mars ılık ve ıslak\nVeyari yükselir"),
        (380, "3,9 milyar", "Manyetik alan söner\nVeyari yeraltına iner"),
        (540, "3,7 milyar", "BÜYÜK PATLAMA\nKristal uzaya savrulur"),
        (690, "~3,7 milyar", "Kristal Ay'a düşer"),
        (840, "500 bin yıl", "Uyuyan gemi\nJüpiter'de mahsur"),
        (990, "Bugün", "Kahraman & Us"),
    ]
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    y0 = 170
    out.append(f'<line x1="30" y1="{y0}" x2="{W-20}" y2="{y0}" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<path d="M760,{y0-12} l8,24 M772,{y0-12} l8,24" stroke="{INK}" stroke-width="2"/>')
    for i, (x, t, a) in enumerate(olaylar):
        renk = ACC if "PATLAMA" in a else (SKY if t in ("Bugün", "500 bin yıl") else INK)
        out.append(f'<circle cx="{x}" cy="{y0}" r="9" fill="{renk}"/>')
        yukari = i % 2 == 0
        ty = y0 - 24 if yukari else y0 + 40
        out.append(_t(x, ty, t + " yıl önce" if t != "Bugün" else t, 12, "bold", renk))
        for k, satir in enumerate(a.split("\n")):
            out.append(_t(x, ty + (-22 - 20 * (len(a.split(chr(10))) - 1 - k) if yukari else 22 + 20 * k), satir, 11))
    out.append("</svg>")
    return "".join(out)


def bagimlilik():
    W, H = 1120, 400
    kutular = {
        "kristal": (20, 40, "Ay Kristali", "Bölüm 1"),
        "mars": (20, 160, "Mars'a gidiş", "Enerji ×3"),
        "ortu": (20, 300, "Radyasyon Örtüsü", "Bölüm 2"),
        "atm": (320, 40, "Atmosfer uçuşu", "Bölüm 3 · Venüs"),
        "kalkan": (320, 170, "Ağır Radyasyon Kalkanı", "Bölüm 4 · Psyche"),
        "ruzgar": (320, 300, "Rüzgâr Sabitleyici", "Bölüm 6 · Neptün"),
        "jup": (610, 170, "JÜPİTER'E GİRİŞ", "Bölüm 7"),
        "kap": (880, 40, "Gemi Kaplaması", "Bölüm 7"),
        "yildiz": (880, 300, "Yıldızlararası", "Bölüm 8+"),
    }
    oklar = [("kristal", "mars"), ("ortu", "kalkan"), ("atm", "jup"), ("kalkan", "jup"), ("ruzgar", "jup"), ("jup", "kap"), ("kap", "yildiz")]
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
           '<defs><marker id="ok2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>']
    bw, bh = 235, 66
    for a, b in oklar:
        x1, y1 = kutular[a][0] + bw, kutular[a][1] + bh / 2
        x2, y2 = kutular[b][0], kutular[b][1] + bh / 2
        if a == "kristal":
            x1, y1, x2, y2 = kutular[a][0] + bw / 2, kutular[a][1] + bh, kutular[b][0] + bw / 2, kutular[b][1]
        if a == "kap":
            x1, y1, x2, y2 = kutular[a][0] + bw / 2 - 20, kutular[a][1] + bh, kutular[b][0] + bw / 2 - 20, kutular[b][1]
        if a == "ortu":
            out.append(f'<path d="M{x1},{y1} C{x1+60},{y1} {x2-60},{y2} {x2},{y2}" stroke="{INK}" stroke-width="2" fill="none" marker-end="url(#ok2)"/>')
            continue
        out.append(f'<path d="M{x1},{y1} C{(x1+x2)/2},{y1} {(x1+x2)/2},{y2} {x2},{y2}" stroke="{INK}" stroke-width="2" fill="none" marker-end="url(#ok2)"/>')
    for k, (x, y, ad, alt) in kutular.items():
        vurgu = k == "jup"
        out.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="{ACC if vurgu else SOFT}" stroke="{ACC if vurgu else "#c7d2fe"}" stroke-width="2"/>')
        out.append(_t(x + bw / 2, y + 28, ad, 11.5, "bold", "#fff" if vurgu else INK))
        out.append(_t(x + bw / 2, y + 52, alt, 11, "normal", "#ffedd5" if vurgu else MUTED))
    out.append("</svg>")
    return "".join(out)


def us_yayi():
    W, H = 1000, 420
    noktalar = [  # bölüm, gerilim (0-10), etiket
        (0, 1, "Uyanış\n\"Bugün ne öğrendin?\""),
        (1, 2, "Merak\nKristal"),
        (2, 3.5, "Hayranlık\nVeyari"),
        (3, 4, "Kaygı\nGezegenler ölür"),
        (4, 6.5, "İlk istek\n\"Yetecek kadarı\""),
        (5, 6, "Ders\n\"Çok hızlı istediler\""),
        (6, 7, "Merak\nNabız"),
        (7, 10, "Ayna\n\"Senin yerine değil\""),
    ]
    x0, x1, yb, yt = 90, W - 110, H - 60, 80
    X = lambda b: x0 + (x1 - x0) * b / 7
    Y = lambda g: yb - (yb - yt) * g / 10
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{MUTED}"/>')
    out.append(f'<line x1="{x0}" y1="{yb}" x2="{x0}" y2="{yt-10}" stroke="{MUTED}"/>')
    out.append(f'<text x="22" y="{(yb+yt)/2}" transform="rotate(-90 22 {(yb+yt)/2})" style="{F};font-size:12px" fill="{MUTED}" text-anchor="middle">Us\'un iç gerilimi</text>')
    d = "M" + " L".join(f"{X(b)},{Y(g)}" for b, g, _ in noktalar)
    out.append(f'<path d="{d}" stroke="{ACC}" stroke-width="3" fill="none"/>')
    for b, g, et in noktalar:
        out.append(f'<circle cx="{X(b)}" cy="{Y(g)}" r="6" fill="{ACC}"/>')
        out.append(_t(X(b), yb + 28, f"B{b}", 12, "bold", INK))
        s = et.split("\n")
        out.append(_t(X(b), Y(g) - 34, s[0], 11, "bold"))
        out.append(_t(X(b), Y(g) - 14, s[1], 10, fill=MUTED))
    out.append("</svg>")
    return "".join(out)


def kayit_perdeleri():
    W, H = 1000, 240
    perdeler = [("I. Dostluk", 1, 2, "#16a34a"), ("II. Değişim", 3, 5, "#d97706"), ("III. Kapan", 6, 9, "#b91c1c")]
    adlar = ["Başlangıç", "İstek", "Sormadan", "Gece", "Eve Dönüş", "Esir", "Çatlak", "Fırtına", "Son"]
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    x0, w = 40, (W - 80) / 9
    for ad, a, b, renk in perdeler:
        out.append(f'<rect x="{x0+(a-1)*w+3}" y="30" width="{(b-a+1)*w-6}" height="34" rx="8" fill="{renk}"/>')
        out.append(_t(x0 + (a - 1 + (b - a + 1) / 2) * w, 52, ad, 14, "bold", "#fff"))
    for i, ad in enumerate(adlar):
        cx = x0 + (i + 0.5) * w
        out.append(f'<circle cx="{cx}" cy="110" r="20" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        out.append(_t(cx, 116, str(i + 1), 15, "bold"))
        out.append(_t(cx, 158, ad, 11))
    for i in (0, 3, 6):
        cx = x0 + (i + 0.5) * w
        out.append(_t(cx, 190, "▲ Us–kahraman", 9, fill=SKY))
    out.append("</svg>")
    return "".join(out)
