# Naskah Video Presentasi Kalkulator Flask

Target durasi: sekitar 10–13 menit. Bicaralah santai dan berhenti sebentar setiap kali mempraktikkan langkah. Rekam layar mulai dari folder proyek yang sudah ada; jangan mengaku sedang merekam proses pembuatan yang sudah lewat.

## 0:00–1:00 — Pembukaan

Halo, nama saya [sebutkan nama]. Di video ini saya menjelaskan proyek Kalkulator Sederhana berbasis Python. Aplikasi ini menghitung dua angka dengan empat operasi dasar, yaitu tambah, kurang, kali, dan bagi. Saya menggunakan Flask supaya program Python bisa diakses melalui halaman web. Proyek ini juga memiliki REST API yang menerima dan mengirim data JSON, serta Dockerfile supaya aplikasi bisa dijalankan dalam container.

Tujuan saya adalah menunjukkan hubungan materi dasar Python dengan aplikasi yang bisa digunakan melalui browser. Saya akan mulai dari struktur folder, lalu menjelaskan logika Python, halaman web, validasi, API, dan Docker.

## 1:00–2:00 — Struktur folder

Di sini ada file app.py sebagai program utama. requirements.txt mencatat Flask yang dibutuhkan. Folder templates berisi index.html untuk halaman kalkulator, sementara folder static berisi style.css untuk tampilannya. Dockerfile dan .dockerignore digunakan saat membangun image Docker. README.md berisi cara menjalankan proyek dan dokumentasi endpoint. File .gitignore mencegah file sementara Python dan lingkungan virtual ikut dimasukkan ke Git.

Saya membuka app.py terlebih dahulu. Bagian import mengambil Flask, fungsi untuk menampilkan template dan JSON, serta tipe Mapping untuk memeriksa data yang masuk.

## 2:00–4:00 — Materi dasar Python

Aplikasi menggunakan variabel first dan second untuk menyimpan angka yang dimasukkan pengguna. Nilainya diubah menjadi float agar desimal juga bisa dihitung. Nama operasi disimpan sebagai string. Operator tambah menggunakan tanda plus, kurang menggunakan minus, kali menggunakan bintang, dan bagi menggunakan garis miring.

Fungsi parse_payload mengambil data dari formulir atau JSON. Fungsi ini memeriksa bahwa data benar-benar berupa kumpulan pasangan nilai, operasi sudah dipilih, dan kedua input bisa diubah menjadi angka. Jika tidak valid, fungsi mengirim kesalahan yang bisa ditangani oleh bagian berikutnya.

Di kelas Calculator ada dictionary yang memasangkan nama operasi dengan fungsi perhitungannya. Metode calculate memakai perulangan for untuk mencari operasi yang dipilih. Jika namanya tidak dikenal, program memberikan ValueError dengan pesan operasi yang tersedia.

## 4:00–5:30 — OOP

Ada dua kelas, yaitu Operation dan Calculator. Operation menjadi kelas dasar. Calculator mewarisi Operation, yang menunjukkan konsep inheritance atau pewarisan. Calculator mengisi cara menghitung sesuai kebutuhan aplikasi.

Di dalam Calculator, dictionary operasi ditulis dengan dua garis bawah sebagai __operations. Ini contoh encapsulation, yaitu state internal kelas tidak dimaksudkan untuk diakses langsung dari luar. Pemakai objek cukup memanggil metode calculate. Objek calculator dibuat satu kali dan digunakan oleh rute Flask.

Saya menggunakan istilah sederhana: kelas adalah rancangan, objek adalah penggunaan nyata dari rancangan tersebut. Kelas Calculator adalah rancangannya, sedangkan calculator adalah objek yang dipakai aplikasi.

## 5:30–6:30 — Halaman web

Sekarang saya tunjukkan index.html. Formulir ini memiliki dua kotak angka dan pilihan operasi. Tombol Hitung mengirim data ke alamat /calculate. Templating Flask mengisi kembali nilai yang dimasukkan pengguna dan menampilkan hasil atau pesan kesalahan.

CSS di static/style.css mengatur warna, jarak, lebar halaman, dan tata letak pada layar kecil. CSS hanya mengatur tampilan. Perhitungannya tetap dilakukan oleh Python di app.py.

## 6:30–8:00 — Demo empat operasi dan validasi

Saya buka aplikasi di browser. Pertama, saya coba tambah, misalnya 8 ditambah 2 hasilnya 10. Lalu saya coba kurang, 8 dikurangi 2 hasilnya 6. Untuk kali, 8 dikali 2 hasilnya 16. Untuk bagi, 8 dibagi 2 hasilnya 4.

Sekarang saya coba memasukkan huruf atau mengosongkan nilai. Formulir browser meminta nilai yang benar. Validasi di backend juga tetap ada, jadi program tidak hanya mengandalkan browser. Saya coba membagi dengan angka kedua nol. Aplikasi menampilkan pesan bahwa angka kedua tidak boleh 0 untuk pembagian. Dengan demikian program tidak berhenti karena pembagian nol.

## 8:00–9:30 — REST API dan JSON

Selain formulir web, ada endpoint POST /api/calculate. REST API memungkinkan program lain mengirim data tanpa membuka halaman formulir. Format pertukaran datanya adalah JSON.

Contoh data masuk adalah operation bernilai tambah, first bernilai 10, dan second bernilai 5. Jika berhasil, server mengirim objek JSON berisi ok bernilai true, nama operasi, dan hasil 15. Jika input salah atau pembagian dengan nol, server mengirim ok bernilai false dan pesan error dengan status HTTP 400.

Bagian calculate_api membaca JSON, memakai validasi yang sama, memanggil objek calculator, kemudian membuat respons dengan jsonify. Jadi logika hitungnya tidak digandakan.

Jika sempat, tunjukkan contoh lewat PowerShell:

```powershell
$body = @{ operation = 'tambah'; first = 10; second = 5 } | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:5000/api/calculate -Method Post -ContentType 'application/json' -Body $body
```

## 9:30–11:00 — Docker

Dockerfile menjelaskan langkah membuat image. Baris pertama memilih image Python, WORKDIR menentukan folder kerja di dalam container, lalu requirements.txt dipakai untuk memasang Flask. Setelah itu file proyek disalin, port 5000 dibuka, dan app.py dijalankan.

Image adalah paket aplikasi beserta lingkungan yang dibutuhkan. Container adalah aplikasi yang sedang berjalan dari image itu. Untuk menjalankan proyek, Docker Desktop harus aktif. Dari folder proyek, perintah build membuat image bernama kalkulator-flask. Perintah run menghubungkan port 5000 komputer dengan port 5000 di container. Setelah itu halaman dibuka melalui alamat lokal 127.0.0.1 port 5000.

Tunjukkan container yang aktif di Docker Desktop atau terminal. Jangan mengatakan container sedang aktif kalau statusnya tidak terlihat aktif saat perekaman.

## 11:00–12:00 — GitHub dan penutup

Proyek ini disimpan pada repository GitHub publik bernama kalkulator. Riwayat commit menunjukkan bagian-bagian proyek secara terpisah: logika Python, antarmuka, Docker, dokumentasi, dan naskah presentasi. Tunjukkan halaman repository dan daftar commit yang benar-benar sudah ada.

Kesimpulannya, proyek ini menggunakan variabel, tipe data, operator, fungsi, percabangan, perulangan, dictionary, class, inheritance, encapsulation, validasi, dan error handling. Flask menghubungkan Python ke halaman web dan JSON API. Docker membantu menjalankan aplikasi dengan lingkungan yang sama. Sekian penjelasan proyek saya, terima kasih.
