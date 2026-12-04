import streamlit as st
from logic.data_loader import load_kos, format_rupiah, label_status

kos_list = load_kos()

st.title("🏠 KosMate")
st.subheader("Cari kos yang cocok dengan kampus, anggaran, dan kebiasaanmu.")
st.write(
    "KosMate membantu mahasiswa membandingkan kos dengan informasi yang terstruktur: "
    "harga, deposit, fasilitas, aturan, dan tanggal pembaruan."
)
st.warning("Prototipe tugas kuliah. Seluruh data kos adalah data demo dan belum diverifikasi.")

with st.form("pencarian_cepat"):
    q = st.text_input("Cari nama kos, area, atau kampus", placeholder="contoh: Babakan Raya")
    if st.form_submit_button("Cari"):
        st.session_state["query_awal"] = q  # dipakai Aflah di pages/search.py
        st.switch_page("pages/search.py")

c1, c2, c3 = st.columns(3)
c1.metric("Listing demo", len(kos_list))
c2.metric("Area", len({k["area"] for k in kos_list}))
harga = [k["harga_bulanan"] for k in kos_list if k.get("harga_bulanan") is not None]
c3.metric("Harga termurah", format_rupiah(min(harga)) if harga else "Belum tersedia")

st.markdown("### Kos rekomendasi (demo)")
cols = st.columns(3)
for col, kos in zip(cols, sorted(kos_list, key=lambda k: k["last_updated"], reverse=True)[:3]):
    with col.container(border=True):
        st.markdown(f"**{kos['nama_kos']}**")
        st.caption(f"📍 {kos['area']}")
        st.write(f"{format_rupiah(kos['harga_bulanan'])} / bulan")
        st.caption(label_status(kos.get("status_data")))
