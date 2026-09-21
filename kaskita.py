# --- PROGRAM KEUANGAN KELAS BERBASIS CLI ---

# --- Untuk simpan variabel atau import library ---
import sqlite3
import datetime

lanjutkan = True

# --- Konfigurasi database ---
conn = sqlite3.connect("database_kas.db")

# --- Mengaktifkan foreign key SQLite
conn.execute("PRAGMA foreign_keys = ON")

# --- Bagian untuk membuat tabel database ---
# Tabel akun
conn.execute("""
    CREATE TABLE IF NOT EXISTS akun (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        peran TEXT NOT NULL,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        aktif INTEGER NOT NULL DEFAULT 1
    ) 
""")
conn.commit()

# Tabel data murid yang sudah daftar akun
conn.execute("""
    CREATE TABLE IF NOT EXISTS murid (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        akun_id INTEGER NOT NULL,
        
        FOREIGN KEY (akun_id)
            REFERENCES akun(id)
            ON DELETE CASCADE
    )
""")
conn.commit()

# Tabel pembayaran kas murid
conn.execute("""
    CREATE TABLE IF NOT EXISTS pembayaran_kas (
        username TEXT NOT NULL,
        total_pembayaran INTEGER NOT NULL,
        periode_bayar INTEGER NOT NULL,
        timestamp TEXT
    ) 
""")
conn.commit()

# Tabel pengeluaran kelas
conn.execute("""
    CREATE TABLE IF NOT EXISTS pengeluaran_kelas (
        nama_pengeluaran TEXT NOT NULL,
        jumlah INTEGER NOT NULL,
        timestamp TEXT
    )
""")

# --- Bagian def fungsi ---
# Def untuk daftar akun
def daftar_akun(peran_baru, username_baru, password_baru):
    try:
        cursor = conn.execute(
            "INSERT INTO akun (peran, username, password) VALUES (?, ?, ?)",
            (peran_baru, username_baru, password_baru)   
        )

        akun_id = cursor.lastrowid

        cursor.execute(
            "INSERT INTO murid (akun_id) VALUES (?)",
            (akun_id,)

        )
        conn.commit()

        print("\n---> Akun baru behasil dibuat! Silahkan login untuk masuk ke program")
        
    except sqlite3.IntegrityError:
        conn.rollback()
        print("\n---> Username sudah digunakan!")

# Def untuk login akun
def login_akun(input_peran, input_username, input_password):
    cursor = conn.execute(
        "SELECT * FROM akun WHERE peran = ? AND username = ? AND password = ?",
        (input_peran, input_username, input_password)
    ) 

    akun = cursor.fetchone()

    if akun is not None:
        if akun[4] == 1:
            print(f"\n---> Login berhasil, Anda login sebagai '{input_peran}'")

            return akun
        else:
            print("\n---> Akun Anda sedang dinonaktifkan")
    else:
        print("\n---> Login gagal! Silahkan coba lagi")
        return False

# Def nonaktifkan akun
def nonaktif_akun(input_username):
    cursor = conn.execute(
        "UPDATE akun SET aktif = 0 WHERE username = ?",
        (input_username,)
    )

    if cursor.rowcount > 0:
        conn.commit()
        print("\n---> Akun berhasil dinonaktifkan")
    else:
        print("\n---> Username tidak ditemukan")

# Def mengaktifkan kembali akun
def aktif_akun(input_username):
    cursor = conn.execute(
        "UPDATE akun SET aktif = 1 WHERE username = ?",
        (input_username,)
    )

    if cursor.rowcount > 0:
        conn.commit()
        print("\n---> Akun berhasil di aktifkan kembali")
    else:
        print("\n---> Username tidak ditemukan")

# Def mencatat pembayaran murid
def catat_pembayaran(username, total_bayar, periode_bayar):
    cursor = conn.execute(
        "SELECT id FROM akun WHERE username = ?", (username,)
    )
    akun = cursor.fetchone()

    if akun is None:
        print("\n---> Username tidak ditemukan")
        return False

    try:
        total_bayar = int(input("Masukkan jumlah uang yang akan dibayar : "))
    except ValueError:
        print("\n---> Input salah! Silahkan masukkan angka")
        return False

    periode_bayar = input("Masukkan periode bayar : ")

    waktu_sekarang = datetime.datetime.now()
    timestamp = waktu_sekarang.strftime("%Y-%m-%d %H:%M:%S")

    conn.execute(
        "INSERT INTO pembayaran_kas (username, total_pembayaran, periode_bayar, timestamp) VALUES (?, ?, ?, ?)", (username, total_bayar, periode_bayar, timestamp) 
    )
    conn.commit()

# Def catat pengeluaran kelas
def catat_pengeluaran():
    nama_pengeluaran = input("Masukkan nama barang : ")
    try:
        jumlah = int(input("Masukkan harga barang : "))
    except ValueError:
        print("\n---> Input salah! Silahkan masukkan angka")
        return False

    waktu_sekarang = datetime.datetime.now()
    timestamp = waktu_sekarang.strftime("%Y-%m-%d %H:%M:%S")

    conn.execute(
        "INSERT INTO pengeluaran_kelas(nama_pengeluaran, jumlah, timestamp) VALUES (?, ?, ?)", (nama_pengeluaran, jumlah, timestamp)
    )
    conn.commit()

# Def lihat riwayat treansaksi
def riwayat_trans():
    cursor = conn.execute("""
        SELECT username, total_pembayaran, timestamp, 'MASUK' FROM pembayaran_kas

        UNION ALL

        SELECT nama_pengeluaran, jumlah, timestamp, 'KELUAR' FROM pengeluaran_kelas

        ORDER BY timestamp
    """)

    riwayat = cursor.fetchall()

    for nama, jumlah, timestamp, jenis in riwayat:
        print(f"[{timestamp}] {jenis} - {nama} - Rp{jumlah}")

# Def rekap pembayaran
def rekap_bayar():
    cursor = conn.execute(
        "SELECT username, SUM(total_pembayaran), MAX(timestamp) FROM pembayaran_kas GROUP BY username"
    )
    rekap = cursor.fetchall()

    for username, total_pembayaran, timestamp in rekap:
        print(f"{username} - Rp{total_pembayaran} - [{timestamp}]")

# Def dashboard kelas
def dashboard():
    cursor_pemasukan = conn.execute(
        "SELECT SUM(total_pembayaran) FROM pembayaran_kas"
    )

    total_pemasukan = cursor_pemasukan.fetchone()[0] or 0

    cursor_pengeluaran = conn.execute(
        "SELECT SUM(jumlah) FROM pengeluaran_kelas"
    )

    total_pengeluaran = cursor_pengeluaran.fetchone()[0] or 0

    saldo_bersih = total_pemasukan - total_pengeluaran

    print(f"Pemasukan kelas     : Rp{total_pemasukan}")
    print(f"Pengeluaran kelas   : Rp{total_pengeluaran}")
    print(f"Saldo bersih        : Rp{saldo_bersih}")

# Def profil akun pengguna
def profil_akun(akun):
    username = akun[2]
    peran = akun[1]
    status = akun[4]

    cursor = conn.execute(
        "SELECT SUM(total_pembayaran), MAX(timestamp) FROM pembayaran_kas WHERE username = ?", (username,)
    )

    total_pembayaran, timestamp_akhir = cursor.fetchone()

    total_pembayaran = total_pembayaran or 0

    if status == 1:
        status_asli = "Aktif"
    else:
        status_asli = "Nonaktif"

    print(f"Username                      : {username}")
    print(f"Peran                         : {peran}")
    print(f"Status                        : {status_asli}")
    print(f"Total pembayaran KAS          : Rp{total_pembayaran}")
    print(f"Timestamp pembayaran terakhir : {timestamp_akhir or 'Belum melakukan pembayaran'}")

# --- Bagian utama program ---
# Halaman utama daftar atau login akun
while lanjutkan == True:
    print("\n===== PROGRAM KEUANGAN KELAS BERBASIS CLI =====")
    print("1. Login akun")
    print("2. Daftar akun baru")
    print("3. Batal")
    try:
        pilihan = int(input("Masukkan pilihan Anda : "))
    except ValueError:
        print("\n---> Input salah! Silahkan masukkan angka")
        continue

    # Bagian login akun
    if pilihan == 1:
        print("\n===== LOGIN AKUN =====")
        input_peran = input("Masukkan peran (pengurus kelas/bendahara/murid) : ").lower()
        input_username = input("Masukkan username Anda : ")
        input_password = input("Masukkan password Anda : ")

        akun = login_akun(input_peran, input_username, input_password)

        if akun:
            # Lanjutan bagian jika login sudah benar
            while lanjutkan == True:
                print("\n===== HALAMAN UTAMA SISTEM KEUANGAN KELAS =====")
                print("1. Masuk sebagai 'Bendahara'")
                print("2. Masuk sebagai 'Pengurus kelas'")
                print("3. Masuk sebagai 'Murid'")
                print("4. Profil akun Anda")
                print("5. Keluar")
                try:
                    pilihan = int(input("Masukkan pilihan Anda : "))
                except ValueError:
                    print("\n---> Input salah! Silahkan masukkan angka")
                    continue

                # Menu bendahara
                if pilihan == 1:
                    # Cek apakah sesuai dengan peran saat login
                    if input_peran == "bendahara":
                        while lanjutkan == True:
                            print("\n===== HALAMAN UTAMA BENDAHARA =====")
                            print("1. Manajemen murid")
                            print("2. Mencatat pembayaran KAS")
                            print("3. Mencatat pengeluaran kelas")
                            print("4. Rekap pembayaran murid")
                            print("5. Riwayat transaksi")
                            print("6. Dashboard kelas")
                            print("7. Keluar")
                            try:
                                pilihan = int(input("Masukkan pilihan Anda : "))
                            except ValueError:
                                print("\n---> Input salah! Silahkan masukkan angka")
                                continue

                            # Jika pilihan bendahara 1
                            if pilihan == 1:
                                while lanjutkan == True:
                                    print("\n===== MANAJEMEN MURID =====")
                                    print("1. Lihat daftar murid")
                                    print("2. Nonaktifkan murid")
                                    print("3. Aktifkan kembali murid")
                                    print("4. Keluar")
                                    try:
                                        pilihan = int(input("Masukkan pilihan Anda : "))
                                    except ValueError:
                                        print("\n---> Input salah! Silahkan masukkan angka")
                                        continue

                                    # Pilihan 1 manajemen murid
                                    if pilihan == 1:
                                        print("\n===== DAFTAR MURID =====")
                                        print("peran - username - status")
                                        print("========================")
                                        cursor = conn.execute(
                                            "SELECT akun.peran, akun.username, akun.aktif FROM murid JOIN akun ON murid.akun_id = akun.id"
                                        )

                                        data_peserta = cursor.fetchall()

                                        for peran, username, aktif in data_peserta:

                                            if aktif == 1:
                                                status = "Aktif"
                                            else:
                                                status = "Nonaktif"

                                            print(f"{peran} - {username} - {status}")

                                    # Pilihan 2 manajemen murid
                                    elif pilihan == 2:
                                        print("\n===== NONAKTIFKAN MURID =====")
                                        input_username = input("Masukkan username akun yang ingin dinonaktifkan : ")
                                        nonaktif_akun(input_username)

                                    # Pilihan 3 manajemen murid
                                    elif pilihan == 3:
                                        print("\n===== AKTIFKAN MURID KEMBALI =====")
                                        input_username = input("Masukkan username akun yang ingin diaktifkan : ")
                                        aktif_akun(input_username)

                                    # Jika pilih 4 maka keluar
                                    elif pilihan == 4:
                                        break

                                    # Bagian jika input angka lebih
                                    else:
                                        print("\n---> Input Anda salah! Silahkan masukkan angka sesuai ketentuan")
                                        lanjutkan = True

                            # Pilihan 2 bendahara
                            elif pilihan == 2:
                                print("\n===== MENCATAT PEMBAYARAN KAS =====")
                                username = input("Masukkan username pengguna yang membayar : ")
                                catat_pembayaran(username, total_bayar="", periode_bayar="")

                            # Pilihan 3 bendahara
                            elif pilihan == 3:
                                print("\n===== MENCATAT PENGELUARAN KELAS =====")
                                catat_pengeluaran()

                            # Pilihan 4 bendahara
                            elif pilihan == 4:
                                print("\n===== REKAP PEMBAYARAN =====")
                                print("username - total bayar - timestamp terbaru")
                                print("============================")
                                rekap_bayar()

                            # Pilihan 5 bendahara
                            elif pilihan == 5:
                                print("\n===== RIWAYAT TRANSAKSI =====")
                                print("timestamp - username - total bayar - periode bayar")
                                print("=============================")
                                riwayat_trans()

                            # Pilihan 6 bendahara
                            elif pilihan == 6:
                                print("\n===== DASHBOARD KELAS =====")
                                dashboard()

                            # Pilihan keluar
                            elif pilihan == 7:
                                break

                            # Jika input angka lebih
                            else:
                                print("\n---> Input Anda salah! Silahkan masukkan angka sesuai ketentuan")
                                lanjutkan = True
                                        
                    # Jika tidak sesuai
                    else:
                        print(f"\n---> Silahkan login sebagai '{input_peran}'!")

                # Menu pengurus kelas
                elif pilihan == 2:
                    # Cek apakah sesuai dengan peran saat login
                    if input_peran == "pengurus kelas":
                        while lanjutkan == True:
                            print("\n===== HALAMAN UTAMA PENGURUS KELAS =====")
                            print("1. Manajemen murid")
                            print("2. Rekap pembayaran")
                            print("3. Riwayat transaksi")
                            print("4. Dashboard kelas")
                            print("5. Keluar")
                            try:
                                pilihan = int(input("Masukkan pilihan Anda : "))
                            except ValueError:
                                print("\n---> Input salah! Silahkan masukkan angka")
                                continue

                            # Pilihan 1 pengurus kelas
                            if pilihan == 1:
                                while lanjutkan == True:
                                    print("\n===== MANAJEMEN MURID =====")
                                    print("1. Lihat daftar murid")
                                    print("2. Nonaktifkan murid")
                                    print("3. Aktifkan kembali murid")
                                    print("4. Keluar")
                                    try:
                                        pilihan = int(input("Masukkan pilihan Anda : "))
                                    except ValueError:
                                        print("\n---> Input salah! Silahkan masukkan angka")
                                        continue

                                    # Pilihan 1 manajemen murid
                                    if pilihan == 1:
                                        print("\n===== DAFTAR MURID =====")
                                        print("peran - username - status")
                                        print("========================")
                                        cursor = conn.execute(
                                            "SELECT akun.peran, akun.username, akun.aktif FROM murid JOIN akun ON murid.akun_id = akun.id"
                                        )

                                        data_peserta = cursor.fetchall()

                                        for peran, username, aktif in data_peserta:

                                            if aktif == 1:
                                                status = "Aktif"
                                            else:
                                                status = "Nonaktif"

                                            print(f"{peran} - {username} - {status}")

                                    # Pilihan 2 manajemen murid
                                    elif pilihan == 2:
                                        print("\n===== NONAKTIFKAN MURID =====")
                                        input_username = input("Masukkan username akun yang ingin dinonaktifkan : ")
                                        nonaktif_akun(input_username)

                                    # Pilihan 3 manajemen murid
                                    elif pilihan == 3:
                                        print("\n===== AKTIFKAN MURID KEMBALI =====")
                                        input_username = input("Masukkan username akun yang ingin diaktifkan : ")
                                        aktif_akun(input_username)

                                    # Jika pilih 4 maka keluar
                                    elif pilihan == 4:
                                        break

                                    # Bagian jika input angka lebih
                                    else:
                                        print("\n---> Input Anda salah! Silahkan masukkan angka sesuai ketentuan")
                                        lanjutkan = True

                            # Pilihan 2 pengurus kelas
                            elif pilihan == 2:
                                print("\n===== REKAP PEMBAYARAN =====")
                                print("username - total bayar - timestamp terbaru")
                                print("============================")
                                rekap_bayar()

                            # Pilihan 3 pengurus kelas
                            elif pilihan == 3:
                                print("\n===== RIWAYAT TRANSAKSI =====")
                                print("timestamp - username - total bayar - periode bayar")
                                print("=============================")
                                riwayat_trans()

                            # Pilihan 4 pengurus kelas
                            elif pilihan == 4:
                                print("\n===== DASHBOARD KELAS =====")
                                dashboard()

                            # Pilihan keluar
                            elif pilihan == 5:
                                break

                            # Jika input angka lebih
                            else:
                                print("\n---> Input Anda salah! Silahkan masukkan angka sesuai ketentuan")
                                lanjutkan = True

                    # Jika tidak sesuai
                    else:
                        print(f"\n---> Silahkan login sebagai '{input_peran}'!")

                # Menu murid
                elif pilihan == 3:
                    # Cek apakah sesuai dengan peran saat login
                    if input_peran == "murid":
                        while lanjutkan == True:
                            print("\n===== HALAMAN UTAMA MURID =====")
                            print("1. Dashboard kelas")
                            print("2. Keluar")
                            try:
                                pilihan = int(input("Masukkan pilihan Anda : "))
                            except ValueError:
                                print("\n---> Input salah! Silahkan masukkan angka")
                                continue

                            # Pilihan 1 murid
                            if pilihan == 1:
                                print("\n===== DASHBOARD KELAS =====")
                                dashboard()

                            # Pilihan 2 murid
                            elif pilihan == 2:
                                break

                            # Jika input angka lebih
                            else:
                                print("\n---> Input Anda salah! Silahkan masukkan angka sesuai ketentuan")
                                lanjutkan = True

                    # Jika tidak sesuai
                    else:
                        print(f"\n---> Silahkan login sebagai '{input_peran}'!")

                # Pilihan 4 menu utama
                elif pilihan == 4:
                    print("\n===== PROFIL AKUN ANDA =====")
                    profil_akun(akun)

                # Jika keluar
                elif pilihan == 5:
                    break

                # Bagian jika input angka lebih
                else:
                    print("\n---> Input Anda salah! Silahkan masukkan angka sesuai ketentuan")
                    lanjutkan = True

    # Bagian daftar akun
    elif pilihan == 2:
        print("\n===== DAFTAR AKUN BARU =====")
        print("PENTING! Ingat baik baik peran, username, dan password Anda!")
        peran_baru = input("Masukkan peran (pengurus kelas/bendahara/murid) : ").lower()
        username_baru = input("Masukkan username Anda : ")
        password_baru = input("Masukkan password Anda : ")

        if peran_baru == "pengurus kelas" or peran_baru == "bendahara" or peran_baru == "murid":
            daftar_akun(peran_baru, username_baru, password_baru)
            lanjutkan = False
        else:
            print("\n---> Peran yang Anda masukkan salah! Silahkan coba daftarkan lagi akun baru dengan peran yang benar")
            continue

    # Bagian jika batal di menu login/daftar akun
    elif pilihan == 3:
        lanjutkan = False

    # Bagian jika input angka lebih
    else:
        print("\n---> Input Anda salah! Silahkan masukkan angka sesuai ketentuan")
        lanjutkan = True

# --- Bagian untuk tutup database ---
conn.close()