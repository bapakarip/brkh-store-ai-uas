import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv
from catalog_data import KATALOG_PRODUK

load_dotenv()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def dapatkan_rekomendasi_ai(kebutuhan_user: str) -> dict:
    daftar_katalog = "\n".join([
        f"- ID: {item['id']} | [{item['kategori']}] {item['nama']} | Harga: Rp {item['harga']:,}"
        for item in KATALOG_PRODUK
    ])

    prompt = f"""
Kamu adalah asisten AI cerdas untuk toko top up game 'BRKH STORE.ID'.
Analisis permintaan pelanggan dan pilihkan SATU produk paling relevan dari daftar katalog statis berikut:

{daftar_katalog}

Permintaan pelanggan: "{kebutuhan_user}"

Kembalikan jawaban HANYA dalam format JSON valid dengan struktur berikut:
{{
    "recommended_id": "kode ID produk yang paling cocok (contoh: MLWDP), atau kosong jika tidak ada",
    "penjelasan": "penjelasan singkat 2-3 kalimat kenapa paket ini direkomendasikan beserta rincian harga/hitungannya",
    "estimasi_total": 28000
}}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.3,
        ),
    )

    return json.loads(response.text)