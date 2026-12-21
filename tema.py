"""Tema balok: hero, keunggulan, kategori, banner, footer."""
import base64

import streamlit as st

M, O, K, H, B, U = "#E3352B", "#FF8A00", "#FFC800", "#16A34A", "#1677E5", "#7C4DDB"
W, G, C = "#F4F4F4", "#2B2F3A", "#8B5A2B"


def gambar(balok):
    """Ubah {(x, y, z): warna} menjadi SVG isometrik dengan tonjolan."""
    isi, xs, ys = [], [], []
    for (x, y, z), warna in sorted(balok.items(), key=lambda i: (sum(i[0]), i[0][2])):
        a, b = (x - y) * 20, (x + y) * 10 - z * 22
        xs += [a - 20, a + 20]
        ys += [b - 16, b + 42]
        for titik, gelap in (
            (f"{a},{b-10} {a+20},{b} {a},{b+10} {a-20},{b}", 0),
            (f"{a-20},{b} {a},{b+10} {a},{b+32} {a-20},{b+22}", .14),
            (f"{a+20},{b} {a},{b+10} {a},{b+32} {a+20},{b+22}", .3),
        ):
            isi.append(f'<polygon points="{titik}" fill="{warna}"/>'
                       f'<polygon points="{titik}" fill="#000" fill-opacity="{gelap}" '
                       'stroke="#000" stroke-opacity=".18"/>')
        if (x, y, z + 1) not in balok:
            isi.append(f'<ellipse cx="{a}" cy="{b-1}" rx="9" ry="4.5" fill="{warna}" stroke="#000" stroke-opacity=".25"/>'
                       f'<ellipse cx="{a}" cy="{b-4}" rx="9" ry="4.5" fill="{warna}" stroke="#fff" stroke-opacity=".6"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{min(xs)-4} {min(ys)-4} '
           f'{max(xs)-min(xs)+8} {max(ys)-min(ys)+8}">{"".join(isi)}</svg>')
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def kotak(xs, ys, zs, warna):
    return {(x, y, z): warna for x in xs for y in ys for z in zs}


R = range
ROKET = {**kotak(R(2), R(2), R(2, 7), W), **kotak(R(2), R(2), [4], B),
         **kotak(R(2), R(2), [7], M), (0, 0, 8): M,
         **{p: M for z in R(1, 4) for p in ((-1, 1, z), (2, 0, z), (0, 2, z))},
         **kotak(R(2), R(2), [1], O), (1, 1, 0): K}
PIALA = {**kotak(R(3), R(3), [0], H), (1, 1, 1): K, **kotak(R(3), R(3), R(2, 5), K),
         **{p: O for p in ((-1, 1, 3), (-1, 1, 4), (3, 1, 3), (3, 1, 4))}}
LAYAR = {**kotak(R(6), [0], R(1, 6), G), **kotak(R(1, 5), [0], R(2, 5), B),
         (1, 0, 4): K, (2, 0, 4): K, (1, 0, 3): H, (2, 0, 3): H, (3, 0, 3): W,
         **kotak(R(6), R(2, 4), [0], W)}
GRAFIK = {(x, y, z): c for x, c in enumerate([M, O, K, H, B, U])
          for y in R(2) for z in R(x + 1)}
POHON = {**kotak([1], [1], R(3), C), **kotak(R(3), R(3), R(3, 5), H), (1, 1, 5): H}
TAMAN = {**kotak(R(9), R(5), [0], H), **kotak(R(3, 5), R(5), [0], B),
         **{(x, y + 1, z + 1): c for (x, y, z), c in POHON.items()},
         **kotak(R(6, 9), R(1, 4), R(1, 3), W), **kotak(R(6, 9), R(1, 4), [3], M),
         (7, 2, 4): M}


def html(isi):
    # Baris dirapatkan agar Markdown tidak menganggapnya blok kode
    st.markdown("".join(b.strip() + " " for b in isi.splitlines()), unsafe_allow_html=True)


CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;800&display=swap');
.stApp{background:#F5F4F0;color:#14161c;font-family:'Outfit',sans-serif}
h1,h2,h3{font-family:'Outfit',sans-serif!important;color:#14161c!important}
.block-container{max-width:1150px}
[data-testid="stSidebar"]{background:#FFD83D}
.nav{display:flex;justify-content:space-between;align-items:center;font-weight:600}
.nav b{font-size:24px;font-weight:800}
.nav a,.tombol{color:#14161c!important;text-decoration:none!important}
.hero{display:grid;grid-template-columns:1fr 1.15fr;gap:16px;align-items:center;padding:32px 0}
.hero h1{font-size:clamp(40px,5vw,66px);line-height:1;font-weight:800;letter-spacing:-2px}
.tombol{display:inline-block;padding:11px 22px;margin:8px 10px 8px 0;border:2px solid #14161c;border-radius:8px;font-weight:600}
.utama{background:#14161c;color:#fff!important}
.angka{display:flex;gap:32px;margin-top:20px}
.angka b{display:block;font-size:30px;font-weight:800}
.pentas{position:relative;height:460px}
.pentas img{position:absolute;filter:drop-shadow(0 22px 18px #0003);animation:apung 5s ease-in-out infinite alternate}
@keyframes apung{to{translate:0 -14px}}
@media (prefers-reduced-motion:reduce){.pentas img{animation:none!important}}
.baris{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin:12px 0 32px}
.unggul{border-left:6px solid;padding-left:12px}
.kartu{border-radius:16px;padding:18px;transition:translate .2s}
.kartu:hover{translate:0 -6px}
.kartu img{width:100%;height:150px;object-fit:contain}
.kartu b{display:block;font-size:19px}
.banner{display:grid;grid-template-columns:1fr 1fr;align-items:center;background:#fff;border-radius:20px;overflow:hidden;margin:40px 0 24px}
.banner img{width:100%;padding:24px;background:#CDE9FF}
.banner div{padding:28px}
[class*="st-key-kartu-"]{background:#fff;border-radius:16px;box-shadow:0 10px 24px #0000000f}
.stDownloadButton button,.stLinkButton a{background:#14161c;color:#fff!important;border-radius:8px}
@media (max-width:760px){.hero,.banner{grid-template-columns:1fr}.pentas{height:340px}}
</style>"""


def pasang():
    st.markdown(CSS, unsafe_allow_html=True)


def header(tugas, profil):
    seni = "".join(
        f'<img src="{gambar(m)}" alt="" style="{s}">' for m, s in (
            (ROKET, "width:25%;left:38%;top:0"),
            (LAYAR, "width:48%;left:0;top:36%;animation-delay:-2s"),
            (PIALA, "width:30%;right:0;top:12%;animation-delay:-1s"),
            (GRAFIK, "width:36%;right:5%;bottom:0;animation-delay:-3s"),
        ))
    matkul = list(dict.fromkeys(t["matkul"] for t in tugas))
    html(f"""<div class="nav"><b>🧱 BalokKuliah</b><span><a href="#katalog">Katalog</a>
    &nbsp;&nbsp;&nbsp;<a href="{profil}">GitHub</a></span></div>
    <div class="hero"><div><h1>Susun ilmu, satu balok setiap tugas</h1>
    <p>Arsip laporan, kode, dan catatan kuliah yang bisa dibaca, dicoba, dan diunduh.</p>
    <a class="tombol utama" href="#katalog">Jelajahi tugas</a><a class="tombol" href="{profil}">Profil GitHub</a>
    <div class="angka"><span><b>{len(tugas)}</b>tugas</span><span><b>{len(matkul)}</b>mata kuliah</span>
    <span><b>{len({t["semester"] for t in tugas})}</b>semester</span></div></div>
    <div class="pentas">{seni}</div></div>""")
    unggul = "".join(
        f'<div class="unggul" style="border-color:{c}"><b>{a}</b><br>{b}</div>' for c, a, b in (
            (M, "Kode terbuka", "Terhubung ke GitHub"), (K, "Siap diunduh", "PDF, Python, notebook"),
            (H, "Pratinjau cepat", "Kode dan rumus di web"), (B, "Mudah dicari", "Filter dan kata kunci")))
    kartu = ""
    for i, nama in enumerate(matkul):
        model, latar = [(ROKET, "#FFE3E0"), (LAYAR, "#DCEBFF"), (GRAFIK, "#FFF0C2"), (PIALA, "#DDF3E3")][i % 4]
        jumlah = sum(t["matkul"] == nama for t in tugas)
        kartu += (f'<div class="kartu" style="background:{latar}"><img src="{gambar(model)}" alt="">'
                  f'<b>{nama}</b>{jumlah} tugas</div>')
    html(f'<div class="baris">{unggul}</div><h2>Jelajahi mata kuliah</h2><div class="baris">{kartu}</div>'
         '<h2 id="katalog">Katalog tugas</h2>')


def footer(nama):
    html(f"""<div class="banner"><img src="{gambar(TAMAN)}" alt="Taman balok"><div>
    <h2>Lebih dari tugas, ini proses belajar</h2><p>Setiap file adalah satu balok yang menyusun pemahaman.</p>
    <a class="tombol utama" href="#katalog">Kembali ke katalog</a></div></div>
    <div class="nav"><b>🧱 BalokKuliah</b><span>{nama}</span></div>""")
