# Handoff Hasan -> Aflah

## Cara run
`pip install -r requirements.txt` lalu `streamlit run app.py` (Streamlit >= 1.36).

## Yang boleh Aflah ubah
`pages/search.py` (ganti isi placeholder), buat `components/kos_card.py`, `components/filters.py`, `logic/search_utils.py`, dan halaman detail (mis. `pages/detail.py`, daftarkan di `app.py` via `st.Page`).
Jangan ubah skema `data/kos.json` tanpa diskusi tim.

## Fungsi tersedia (`logic/data_loader.py`)
`load_kos()`, `get_kos_by_id(id)`, `format_rupiah(n)`, `format_ya_tidak(b)`, `label_status(s)`

```python
from logic.data_loader import load_kos, format_rupiah
for k in load_kos(): print(k["nama_kos"], format_rupiah(k["harga_bulanan"]))
```

## Skema listing
- Identitas: `id`, `nama_kos`, `area`, `alamat_ringkas`, `deskripsi`
- Harga: `harga_bulanan` (int), `deposit` (int|null), `biaya_listrik` {`termasuk_dalam_sewa` bool|null, `estimasi_bulanan` int|null}, `biaya_lain` [{`nama`,`jumlah`,`jenis`: awal|bulanan}], `periode_sewa`
- Kamar: `tipe_kamar` (Single|Sharing), `ukuran_opsional` (m2|null), `kamar_mandi_dalam`, `furnished`
- `fasilitas`: wifi, ac, laundry, parkir, dapur, keamanan (bool)
- `aturan`: jam_malam, akses_tamu, khusus_gender (null = campur/tidak disebut), aturan_hewan
- Lokasi: `kampus_tujuan`, `jarak_estimasi_km`, `catatan_akses`
- Info: `foto` (list, kosong = pakai placeholder), `kontak_demo`, `last_updated` (YYYY-MM-DD), `status_data` (demo_terbaru | demo_perlu_konfirmasi | demo_belum_lengkap)

## Catatan kasus tepi di data
KOS-004 deposit null, KOS-007 listrik tidak diketahui, KOS-010 ukuran null. UI harus menampilkan "Belum tersedia".

## Belum selesai
Search, filter, detail, Compare, skor, biaya.

## Catatan
`pages/` dipakai bersama `st.navigation` di `app.py`, jadi tidak ada menu ganda otomatis dari Streamlit.
