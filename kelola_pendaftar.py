# ==============================================================================
# PROGRAM SEDERHANA PYTHON: PENGELOLA DATA PENDAFTAR UKM IT
# Cocok untuk pemula yang sedang belajar konsep dasar Python:
# Variabel, List, Dictionary, Fungsi (def), Input/Output, dan Perulangan (while).
# ==============================================================================

# 1. Menyiapkan data awal menggunakan "List" yang berisi kumpulan "Dictionary"
# List disimbolkan dengan tanda kurung siku [ ]
# Dictionary disimbolkan dengan tanda kurung kurawal { }
daftar_mahasiswa = [
    {
        "nama": "Ahmad Rayhan",
        "nim": "202601001",
        "divisi": "Web Development"
    },
    {
        "nama": "Siti Nurhaliza",
        "nim": "202601002",
        "divisi": "UI/UX Design"
    }
]

# 2. Fungsi untuk menampilkan seluruh data mahasiswa pendaftar
def tampilkan_pendaftar():
    print("\n" + "=" * 50)
    print("      DAFTAR MAHASISWA YANG SUDAH MENDAFTAR")
    print("=" * 50)
    
    # Memeriksa apakah daftar_mahasiswa masih kosong
    if len(daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa yang mendaftar.")
        return

    # Melakukan perulangan (looping) untuk membaca data satu per satu
    # enumerate() digunakan untuk memberikan nomor urut otomatis (mulai dari 1)
    for nomor, mhs in enumerate(daftar_mahasiswa, start=1):
        print(f"{nomor}. Nama   : {mhs['nama']}")
        print(f"   NIM    : {mhs['nim']}")
        print(f"   Divisi : {mhs['divisi']}")
        print("-" * 50)

# 3. Fungsi untuk menambahkan pendaftar baru lewat terminal
def tambah_pendaftar():
    print("\n--- FORMULIR PENDAFTARAN MAHASISWA BARU ---")
    
    # Mengambil input teks dari pengguna menggunakan fungsi input()
    nama_baru = input("Masukkan Nama Lengkap : ")
    nim_baru = input("Masukkan NIM          : ")
    
    print("\nPilihan Divisi:")
    print("1. Web Development")
    print("2. Python & AI")
    print("3. UI/UX Design")
    print("4. Cyber Security")
    pilihan = input("Pilih nomor divisi (1/2/3/4): ")
    
    # Percabangan logika if-elif-else untuk menentukan nama divisi
    if pilihan == "1":
        divisi_terpilih = "Web Development"
    elif pilihan == "2":
        divisi_terpilih = "Python & AI"
    elif pilihan == "3":
        divisi_terpilih = "UI/UX Design"
    elif pilihan == "4":
        divisi_terpilih = "Cyber Security"
    else:
        divisi_terpilih = "Umum / Belum Memilih"

    # Membuat dictionary data mahasiswa baru
    mahasiswa_baru = {
        "nama": nama_baru,
        "nim": nim_baru,
        "divisi": divisi_terpilih
    }

    # Memasukkan data baru ke dalam list menggunakan .append()
    daftar_mahasiswa.append(mahasiswa_baru)
    
    print(f"\n[SUKSES] Selamat! {nama_baru} berhasil ditambahkan ke UKM IT.")

# 4. Program Utama yang berjalan terus-menerus menggunakan while True
while True:
    print("\n" + "#" * 40)
    print("    SISTEM DATA UKM IT TECHNOVERSE")
    print("#" * 40)
    print("1. Lihat Siapa Saja yang Sudah Mendaftar")
    print("2. Tambah Pendaftar Baru")
    print("3. Keluar dari Program")
    
    menu = input("Pilih menu (1/2/3): ")

    if menu == "1":
        tampilkan_pendaftar()
    elif menu == "2":
        tambah_pendaftar()
    elif menu == "3":
        print("\nTerima kasih! Tetap semangat belajar Python ya! 👋")
        break
    else:
        print("\nPilihan tidak valid. Silakan ketik angka 1, 2, atau 3.")

