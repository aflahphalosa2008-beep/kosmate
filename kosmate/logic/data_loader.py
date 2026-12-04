"""Modul data KosMate (Tahap 1 - Hasan).

Kontrak fungsi untuk anggota lain:
    load_kos()            -> list[dict]  seluruh listing
    get_kos_by_id(id)     -> dict | None satu listing
    format_rupiah(nilai)  -> str         "Rp 1.100.000" atau "Belum tersedia"
    format_ya_tidak(nilai)-> str         "Ya" / "Tidak" / "Belum tersedia"

Aturan penting: nilai yang tidak diketahui disimpan sebagai None (bukan 0).
UI wajib menangani None dan menampilkan "Belum tersedia".
"""
import json
from pathlib import Path
from typing import Any, Optional

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "kos.json"
BELUM_TERSEDIA = "Belum tersedia"
REQUIRED_FIELDS = ("id", "nama_kos", "area", "harga_bulanan")

STATUS_LABEL = {
    "demo_terbaru": "Data demo - terbaru",
    "demo_perlu_konfirmasi": "Data demo - perlu konfirmasi (data lama)",
    "demo_belum_lengkap": "Data demo - belum lengkap",
}


def load_kos(path: Path = DATA_PATH) -> list[dict]:
    """Baca dataset kos dan validasi dasar (field wajib, ID unik)."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("kos.json harus berisi list listing.")
    seen = set()
    for item in data:
        missing = [k for k in REQUIRED_FIELDS if k not in item]
        if missing:
            raise ValueError(f"Listing {item.get('id', '?')} kekurangan field: {missing}")
        if item["id"] in seen:
            raise ValueError(f"ID listing duplikat: {item['id']}")
        seen.add(item["id"])
    return data


def get_kos_by_id(kos_id: str, data: Optional[list[dict]] = None) -> Optional[dict]:
    for item in data if data is not None else load_kos():
        if item["id"] == kos_id:
            return item
    return None


def format_rupiah(nilai: Any) -> str:
    if nilai is None:
        return BELUM_TERSEDIA
    return "Rp " + f"{int(nilai):,}".replace(",", ".")


def format_ya_tidak(nilai: Optional[bool]) -> str:
    if nilai is None:
        return BELUM_TERSEDIA
    return "Ya" if nilai else "Tidak"


def label_status(status: Optional[str]) -> str:
    return STATUS_LABEL.get(status or "", BELUM_TERSEDIA)
