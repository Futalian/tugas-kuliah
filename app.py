"""Portofolio & arsip tugas kuliah. Jalankan: streamlit run app.py"""
from urllib.parse import quote
from urllib.request import urlopen

import streamlit as st

import tema

# ========== GANTI BAGIAN INI ==========
NAMA = "Najib Ahmad Al-Ghifari"
PRODI = "S1 Fisika, Universitas Anda"
BIO = "Mahasiswa muidnya pa nanang"
GITHUB_USER = "Futalian"
REPO = "tugas-kuliah"
BRANCH = "main"

# "path" = lokasi file di repositori (huruf besar/kecil harus sama persis).
# URL halaman: https://github.com/<user>/<repo>/blob/<branch>/<path>
# URL raw:     https://raw.githubusercontent.com/<user>/<repo>/<branch>/<path>
# Pratinjau: isi "kode" (Python) dan/atau "rumus" (LaTeX); keduanya opsional.
TASKS = [
    {
        "judul": "Simulasi Gerak Parabola dengan Hambatan Udara",
        "kode_mk": "FI101", "matkul": "Fisika Dasar", "semester": 1,
        "deskripsi": "Integrasi numerik metode Euler untuk lintasan proyektil dengan gaya hambat kuadratik.",
        "kata_kunci": "euler kinematika proyektil",
        "path": "semester-1/algoritma/PROYEK Akhir ALPRO 2026.pdf",
        "kode": """def langkah(x, y, vx, vy, dt, k=0.01, g=9.81):
    v = (vx**2 + vy**2) ** 0.5
    vx -= k * v * vx * dt
    vy -= (g + k * v * vy) * dt
    return x + vx * dt, y + vy * dt, vx, vy""",
        "rumus": r"m\frac{d\vec v}{dt} = m\vec g - b\,|\vec v|\,\vec v",
    },
    {
        "judul": "Laporan Praktikum Bandul Matematis",
        "kode_mk": "FI101", "matkul": "Fisika Dasar", "semester": 1,
        "deskripsi": "Penentuan percepatan gravitasi dari periode bandul beserta analisis ketidakpastian.",
        "kata_kunci": "praktikum gravitasi osilasi",
        "path": "semester-1/fisika-dasar/laporan_bandul.pdf",
        "rumus": r"T = 2\pi\sqrt{\frac{L}{g}} \;\Rightarrow\; g = \frac{4\pi^2 L}{T^2}",
    },
    {
        "judul": "Implementasi dan Perbandingan Algoritma Pengurutan",
        "kode_mk": "IF102", "matkul": "Algoritma & Pemrograman", "semester": 2,
        "deskripsi": "Perbandingan waktu eksekusi bubble sort dan merge sort pada berbagai ukuran data.",
        "kata_kunci": "sorting kompleksitas big-o",
        "path": "semester-2/alpro/sorting.py",
        "kode": """def merge_sort(a):
    if len(a) <= 1:
        return a
    m = len(a) // 2
    kiri, kanan = merge_sort(a[:m]), merge_sort(a[m:])
    hasil = []
    while kiri and kanan:
        hasil.append((kiri if kiri[0] <= kanan[0] else kanan).pop(0))
    return hasil + kiri + kanan""",
        "rumus": r"T(n) = 2T(n/2) + O(n) = O(n \log n)",
    },
    {
        "judul": "Deret Fourier Gelombang Persegi",
        "kode_mk": "FI201", "matkul": "Matematika Fisika", "semester": 3,
        "deskripsi": "Aproksimasi gelombang persegi dengan jumlah parsial dan pengamatan fenomena Gibbs.",
        "kata_kunci": "fourier gibbs notebook",
        "path": "semester-3/matfis/deret_fourier.ipynb",
        "kode": """import numpy as np

def persegi(x, N):
    n = np.arange(1, 2 * N, 2)[:, None]
    return 4 / np.pi * np.sum(np.sin(n * x) / n, axis=0)""",
        "rumus": r"f(x) = \frac{4}{\pi}\sum_{k=1}^{\infty}\frac{\sin((2k-1)x)}{2k-1}",
    },
    {
        "judul": "Persamaan Diferensial Osilator Teredam",
        "kode_mk": "FI201", "matkul": "Matematika Fisika", "semester": 3,
        "deskripsi": "Solusi analitik PDB orde dua untuk kasus kurang teredam, kritis, dan sangat teredam.",
        "kata_kunci": "pdb osilasi redaman",
        "path": "semester-3/matfis/osilator_teredam.pdf",
        "rumus": r"\ddot x + 2\gamma\dot x + \omega_0^2 x = 0",
    },
]
# ======================================

st.set_page_config(page_title=f"Portofolio {NAMA}", page_icon="🧱", layout="wide")
tema.pasang()

PROFIL_URL = f"https://github.com/{GITHUB_USER}"


@st.cache_data(ttl=600, show_spinner=False)
def ambil_file(url):
    """Unduh isi file; None jika gagal (salah path, repo privat, offline)."""
    try:
        with urlopen(url, timeout=8) as respons:
            return respons.read()
    except (OSError, ValueError):
        return None


with st.sidebar:
    st.title(NAMA)
    st.caption(PRODI)
    st.write(BIO)
    st.link_button("Profil GitHub", PROFIL_URL, use_container_width=True)
    st.divider()
    st.subheader("Filter")
    semester = st.selectbox(
        "Semester", ["Semua"] + sorted({t["semester"] for t in TASKS})
    )
    per_semester = [t for t in TASKS if semester in ("Semua", t["semester"])]
    matkul = st.selectbox(
        "Mata kuliah", ["Semua"] + sorted({t["matkul"] for t in per_semester})
    )

tema.header(TASKS, PROFIL_URL)
cari = st.text_input("Cari tugas", placeholder="Judul atau kata kunci, mis. fourier")

hasil = []
for t in per_semester:
    teks = " ".join(
        [t["judul"], t["deskripsi"], t["kata_kunci"], t["matkul"], t["kode_mk"]]
    ).lower()
    if matkul in ("Semua", t["matkul"]) and all(k in teks for k in cari.lower().split()):
        hasil.append(t)

st.caption(f"Menampilkan {len(hasil)} dari {len(TASKS)} tugas")
if not hasil:
    st.info("Tidak ada tugas yang cocok. Coba kata kunci lain atau ubah filter.")

for i, t in enumerate(hasil):
    path = quote(t["path"])
    url_blob = f"{PROFIL_URL}/{REPO}/blob/{BRANCH}/{path}"
    url_raw = f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO}/{BRANCH}/{path}"

    with st.container(border=True, key=f"kartu-{i % 4}-{i}"):
        st.subheader(t["judul"])
        st.caption(f"{t['kode_mk']} {t['matkul']}, Semester {t['semester']}")
        st.write(t["deskripsi"])

        kiri, kanan = st.columns(2)
        kiri.link_button("Lihat di GitHub", url_blob, use_container_width=True)
        data = ambil_file(url_raw)
        if data is not None:
            kanan.download_button(
                "Unduh file",
                data,
                file_name=t["path"].split("/")[-1],
                key=t["path"],
                use_container_width=True,
            )
        else:
            kanan.link_button("Buka file raw", url_raw, use_container_width=True)

        if t.get("kode") or t.get("rumus"):
            with st.expander("Pratinjau cepat"):
                if t.get("rumus"):
                    st.latex(t["rumus"])
                if t.get("kode"):
                    st.code(t["kode"], language="python")

tema.footer(NAMA)
