from logic.data_loader import load_kos, get_kos_by_id, format_rupiah

def test_load_minimal_8_listing():
    assert len(load_kos()) >= 8

def test_id_unik():
    ids = [k["id"] for k in load_kos()]
    assert len(ids) == len(set(ids))

def test_get_by_id():
    assert get_kos_by_id("KOS-001")["nama_kos"]
    assert get_kos_by_id("TIDAK-ADA") is None

def test_format_rupiah_none_bukan_nol():
    assert format_rupiah(None) == "Belum tersedia"
    assert format_rupiah(1100000) == "Rp 1.100.000"
