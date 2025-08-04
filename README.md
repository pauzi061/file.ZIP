
# 📦 Retail Dashboard Streamlit

Dashboard interaktif untuk monitoring *inbound*, *inventory stock*, dan *lokasi penyimpanan produk* untuk perusahaan retail.

## 🚀 Fitur

- Login dengan hak akses (Admin & Gudang)
- Visualisasi tren inbound harian
- Deteksi produk dengan stok rendah
- Tampilan lokasi produk dalam bentuk treemap

## 🗂️ Struktur Folder

```
.
├── app.py
├── requirements.txt
└── sample_csv/
    ├── inbound_data.csv
    ├── inventory_stock.csv
    └── lokasi_produk.csv
```

## 🛠️ Cara Menjalankan (Lokal)

1. Install dependensi:

```bash
pip install -r requirements.txt
```

2. Jalankan aplikasi:

```bash
streamlit run app.py
```

## ☁️ Deploy ke Streamlit Cloud

1. Upload semua file ke GitHub (termasuk `sample_csv/`)
2. Buka [streamlit.io/cloud](https://streamlit.io/cloud) dan hubungkan ke repo
3. Atur:
   - **File name**: `app.py`
   - **Branch**: `main`
4. Klik **Deploy**

## 🔐 Login Default

| Username | Password   | Role   |
|----------|------------|--------|
| admin    | admin123   | Admin  |
| staff    | staff123   | Gudang |

---

Lisensi: MIT
