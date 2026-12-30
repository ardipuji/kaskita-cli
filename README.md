# :moneybag: Sistem Keuangan Kelas :snake:

**Sistem Keuangan Kelas** adalah program berbasis CLI (*Command Line Interface*) Python yang digunakan untuk membantu mengelola keuangan kelas secara terstruktur. Program ini menyediakan fitur autentikasi pengguna berdasarkan peran, pencatatan pembayaran iuran, pengelolaan pengeluaran kelas, rekap pembayaran, riwayat transaksi, serta dashboard keuangan kelas.

### :sparkles: Fitur Utama
- Sistem login dan registrasi pengguna.
- Autentikasi berdasarkan peran pengguna.
- Hak akses fitur yang berbeda berdasarkan peran.
- Pengelolaan data siswa.
- Pencatatan pembayaran iuran kelas.
- Pencatatan pengeluaran kelas.
- Rekap pembayaran siswa.
- Riwayat transaksi pemasukan dan pengeluaran.
- Dashboard keuangan kelas.
- Profil pengguna.
- Penyimpanan data menggunakan SQLite.
- Pencatatan waktu transaksi menggunakan timestamp.

### :gear: Cara Menjalankan Program
Pastikan komputer Anda sudah terinstal Python 3.8 atau yang lebih baru (dikembangkan menggunakan Python 3.12). Untuk menjalankan program ini, silahkan ikuti panduan berikut ini:

1. **Unduh kode program:**
```bash
git clone https://github.com/ardipuji/kaskita-cli.git
```

2. **Masuk ke folder proyek:**
```bash
cd kaskita-cli
```

3. **Jalankan program kaskita:**
```bash
python kaskita.py
```
```bash
py kaskita.py
```

### :file_folder: Struktur Folder

Berikut adalah struktur susunan file di dalam proyek ini:

```text
kaskita-cli/
|
├── kaskita.py                      # File utama program
├── database_kas.db                 # File database
|
├── img/                            # Folder penyimpan screenshots
│   ├── daftar-akun.png             # Screenshot halaman daftar akun
│   ├── daftar-login-akun.png       # Screenshot halaman pilihan daftar atau login akun
│   ├── halaman-bendahara.png       # Screenshot halaman utama bendahara
│   ├── halaman-murid.png           # Screenshot halaman utama murid
│   ├── halaman-pengurus-kelas.png  # Screenshot halaman utama pengurus kelas
│   ├── halaman-utama.png           # Screenshot halaman utama program
│   ├── login-akun.png              # Screenshot halaman login akun
│   └── profil-akun.png             # Screenshot profil akun pengguna
|
└── README.md                       # Dokumentasi proyek
```

### :camera_flash: Preview
Berikut ini beberapa tampilan Sistem Keuangan Kelas yang berjalan di CLI.

1. Tampilan halaman untuk mendaftarkan akun dan login akun.

![Gambar halaman daftar & login akun](img/daftar-login-akun.png)

2. Tampilan halaman mendaftarkan akun baru.

![Gambar halaman daftar akun baru](img/daftar-akun.png)

3. Tampilan halaman login akun.

![Gambar halaman login akun](img/login-akun.png)

4. Tampilan utama program.

![Gambar tampilan utama program](img/halaman-utama.png)

5. Tampilan halaman utama sebagai pengurus kelas.

![Gambar tampilan halaman utama pengurus kelas](img/halaman-pengurus-kelas.png)

6. Tampilan halaman utama sebagai bendahara.

![Gambar tampilan halaman utama bendahara](img/halaman-bendahara.png)

7. Tampilan halaman utama sebagai murid.

![Gambar tampilan halaman utama murid](img/halaman-murid.png)

8. Tampilan profil akun.

![Gambar tampilan profil akun](img/profil-akun.png)

## :man_technologist: Author

Dikembangkan oleh **Ardi**

- :email: **Email:** [ardipuji.dev@email.com](mailto:ardipuji.dev@email.com)
- :link: **GitHub:** [@ardipuji](https://github.com/ardipuji)

---
*Terbuka untuk saran, masukan, maupun peluang kolaborasi!*
