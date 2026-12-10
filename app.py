from flask import Flask, render_template, request, jsonify
from datetime import datetime
from catalog_data import KATALOG_PRODUK
from ai_service import dapatkan_rekomendasi_ai

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', produk_list=KATALOG_PRODUK)

@app.route('/api/rekomendasi', methods=['POST'])
def api_rekomendasi():
    data = request.get_json()
    prompt_user = data.get('prompt', '').strip()

    if not prompt_user:
        return jsonify({"error": "Silakan masukkan kebutuhan atau budget kamu terlebih dahulu."}), 400

    try:
        hasil_ai = dapatkan_rekomendasi_ai(prompt_user)
        return jsonify(hasil_ai)
    except Exception as e:
        return jsonify({"error": f"Gagal memproses permintaan AI: {str(e)}"}), 500

@app.route('/api/checkout', methods=['POST'])
def api_checkout():
    data = request.get_json()
    kode_invoice = f"BRKH-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    return jsonify({
        "status": "sukses",
        "invoice": kode_invoice,
        "item": data.get("nama_item"),
        "tujuan": data.get("user_id"),
        "metode": data.get("metode")
    })

if __name__ == '__main__':
    app.run(debug=True)