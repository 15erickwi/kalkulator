# Kalkulator Sederhana Flask

Aplikasi web kalkulator dengan backend Python Flask. Aplikasi hanya menyediakan empat operasi dasar: tambah, kurang, kali, dan bagi. Input diperiksa di backend, pembagian dengan nol ditolak, dan kesalahan ditampilkan dengan pesan yang jelas.

## Struktur folder

```text
kalkulator/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
├── PRESENTASI.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Menjalankan di Windows

Pasang Python 3.10 atau lebih baru. Buka PowerShell di folder proyek, lalu jalankan:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Jika PowerShell menolak aktivasi lingkungan virtual, gunakan Command Prompt dan jalankan `.venv\Scripts\activate.bat`. Buka `http://127.0.0.1:5000` di browser. Hentikan server dengan `Ctrl+C`.

## REST API JSON

Endpoint `POST /api/calculate` menerima JSON. Contoh:

```json
{"operation":"tambah","first":10,"second":5}
```

Jawaban berhasil:

```json
{"ok":true,"operation":"tambah","result":15.0}
```

Jika input tidak valid atau operasi membagi dengan nol, server mengembalikan status HTTP 400 dan objek JSON dengan `ok: false` serta pesan error. Operasi yang tersedia: `tambah`, `kurang`, `kali`, dan `bagi`.

## Menjalankan dengan Docker

Pastikan Docker Desktop aktif, lalu dari folder proyek jalankan:

```powershell
docker build -t kalkulator-flask .
docker run --rm -p 5000:5000 kalkulator-flask
```

Buka `http://127.0.0.1:5000`. Hentikan container dengan `Ctrl+C`.

## Materi dasar Python

- **Variabel dan tipe data:** nilai angka memakai `float`; nama operasi dan pesan memakai `str`.
- **Operator:** `+`, `-`, `*`, dan `/` menghitung empat operasi dasar.
- **Fungsi:** `parse_payload`, `_divide`, dan `calculate` memecah pekerjaan menjadi bagian kecil.
- **Percabangan dan perulangan:** validasi memilih penanganan yang tepat; `for` mencari operasi dalam dictionary.
- **Dictionary:** memetakan nama operasi ke fungsi penghitung.
- **Error handling:** `try/except` menangani data bukan angka, operasi yang tidak dikenal, dan pembagian nol.
- **OOP:** `Calculator` mewarisi `Operation` (inheritance). Atribut `__operations` menjadi state internal kelas (encapsulation), yang dipakai melalui metode `calculate`.
- **Web dan JSON:** Flask menangani halaman dan REST endpoint; `jsonify` mengirim hasil JSON.

## Presentasi

Repository proyek: [15erickwi/kalkulator](https://github.com/15erickwi/kalkulator). Naskah dan alur demo 10–13 menit ada di [PRESENTASI.md](PRESENTASI.md). Naskah tersebut membantu merekam video, tetapi file videonya perlu direkam terpisah.
