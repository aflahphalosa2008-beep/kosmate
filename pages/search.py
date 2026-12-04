"""PLACEHOLDER Tahap 1. AFLAH: ganti seluruh isi file ini dengan halaman
Explore/Search (kartu, pencarian, filter, sorting)."""
import streamlit as st
from logic.data_loader import load_kos, format_rupiah

st.title("🔎 Explore / Search")
st.info("Halaman ini masih placeholder. Pencarian dan filter dikerjakan Aflah (Tahap 2).")

kos_list = load_kos()
st.caption(f"Data berhasil dibaca: {len(kos_list)} listing demo.")
if st.session_state.get("query_awal"):
    st.caption(f"Kata kunci dari Home: {st.session_state['query_awal']}")

for kos in kos_list:
    st.write(f"- **{kos['nama_kos']}** - {kos['area']} - {format_rupiah(kos['harga_bulanan'])}")
