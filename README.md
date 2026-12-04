<<<<<<< HEAD
# KosMate

Website pencarian dan perbandingan kos untuk mahasiswa (proyek DDP1). Dibangun dengan Python + Streamlit.

> **Semua data kos adalah DATA DEMO**, bukan listing nyata dan belum diverifikasi. Kontak adalah placeholder.

## Masalah & target pengguna
Informasi kos tersebar dan tidak seragam. Target: mahasiswa baru, perantau, mahasiswa yang ingin pindah kos, dan orang tua/wali.

## Status fitur
- [x] Tahap 1 (Hasan): fondasi, dataset demo (10 listing), data loader, Home, Search placeholder
- [ ] Tahap 2 (Aflah): search, filter, sorting, kartu, detail
- [ ] Tahap 3 (Rainsa): KosMatch Score, Compare, Total Cost Preview
- [ ] Tahap 4 (Nanda): integrasi, UI polish, testing, dokumentasi final

## Cara install & menjalankan
```bash
git clone https://github.com/USERNAME/kosmate.git
cd kosmate
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Jalankan tes: `pip install pytest` lalu `python -m pytest`

## Struktur folder
```
kosmate/
├── app.py              # entry point + navigasi
├── requirements.txt
├── data/kos.json       # dataset demo
├── logic/data_loader.py
├── pages/home.py, search.py
├── components/         # kartu, filter (Aflah)
└── tests/test_logic.py
```

## Skema data
Lihat `HANDOFF.md`. Nilai tidak diketahui = `null` (tidak pernah dianggap 0).

## KosMatch Score & kalkulasi biaya
Akan dijelaskan setelah Tahap 3.

## Anggota
Hasan (fondasi), Aflah (search/filter), Rainsa (fitur pembeda), Nanda (integrasi).
=======
# ddp1-lab-git
>>>>>>> 3755da39a0f9d170ee223b4e7b08890c3a12059b
