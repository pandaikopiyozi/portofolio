# 🚀 UKM IT TECHNOVERSE - Website Resmi Komunitas Mahasiswa Pemula

Website resmi untuk Unit Kegiatan Mahasiswa (UKM) bidang Teknologi Informasi (**UKM IT TECHNOVERSE**) yang dirancang khusus untuk mahasiswa pemula. Dibuat murni menggunakan **HTML5, CSS3, dan Modern JavaScript (Vanilla JS)** tanpa dependensi framework rumit, sehingga sangat mudah dipelajari, dimodifikasi, dan dikembangkan lebih lanjut.

---

## ✨ Fitur Utama Website

1. **🎨 Desain Modern & Colorful**:
   - Memadukan palet warna modern (*Indigo Modern, Cyan Glow, Emerald Accent*) dengan efek glassmorphism, gradasi halus, dan tipografi rapi (*Plus Jakarta Sans* & *Fira Code*).
2. **📱 Responsif (Mobile-Friendly)**:
   - Tampilan otomatis menyesuaikan berbagai ukuran layar (HP/Smartphone, Tablet, Laptop, dan Desktop) dengan navigasi Hamburger Menu interaktif.
3. **🌓 Dark Mode & Light Mode**:
   - Dilengkapi tombol pengubah tema gelap/terang di navbar yang secara otomatis menyimpan preferensi pengguna di `localStorage` peramban.
4. **🏠 Halaman Beranda Interaktif**:
   - **Hero Section**: Headline memikat, statistik UKM, dan visual IDE mockup koding dengan animasi floating badge.
   - **Tentang Kami**: Alasan & keunggulan bergabung bagi mahasiswa pemula (kurikulum dari nol, mentoring senior, portofolio).
   - **4 Divisi Peminatan**: Web Development, Python & AI Dasar, UI/UX Design (Figma), dan Cyber Security & Jaringan.
5. **📢 Informasi Kegiatan & Filter Kategori**:
   - Menampilkan agenda workshop, webinar, dan hackathon kampus.
   - Dilengkapi tombol filter kategori (*Semua, Workshop, Webinar, Hackathon*) yang menyaring kartu kegiatan secara instan.
6. **📅 Jadwal Belajar Mingguan**:
   - Jadwal kelas rutin di lab komputer kampus lengkap dengan hari, jam, topik materi, dan lokasi/hybrid link.
   - Tab interaktif untuk menyaring jadwal per divisi.
7. **📝 Tombol & Formulir Pendaftaran Cepat**:
   - **Modal Pop-up**: Mahasiswa dapat mendaftar langsung dari halaman mana saja tanpa berpindah halaman.
   - **Halaman Khusus (`daftar.html`)**: Formulir lengkap untuk dibagikan via grup WhatsApp / media sosial kampus.
   - **Validasi & Toast Notification**: Notifikasi popup berhasil yang interaktif tanpa perlu reload halaman.

---

## 📁 Struktur & Fungsi Setiap File

Berikut adalah struktur direktori proyek dan fungsi masing-masing berkas:

```text
proyek uji coba/
│
├── index.html          # Halaman Beranda Utama
├── daftar.html         # Halaman Khusus Formulir Pendaftaran Lengkap
│
├── css/
│   └── style.css       # Seluruh Aturan Desain & Styling Website
│
├── js/
│   └── script.js       # Logika Interaktivitas & Dinamika Website
│
└── README.md           # Panduan Dokumentasi & Cara Menjalankan
```

### 1. `index.html` (Halaman Utama)
- **Fungsi**: Berkas pintu masuk utama (*landing page*) website.
- **Isi Konten**:
  - `<header>`: Navbar tetap (*sticky*), logo brand, menu navigasi, tombol dark mode, dan tombol pendaftaran cepat.
  - `<section class="hero">`: Area sambutan utama beranda dengan teks ajakan, tombol aksi, angka statistik, dan visual kartu koding.
  - `<section class="why-join-section">`: Informasi tentang keuntungan belajar bersama UKM IT.
  - `<section class="divisions-section">`: Kartu-kartu divisi peminatan teknologi.
  - `<section class="activities-section">`: Agenda kegiatan terkini dengan tombol filter kategori.
  - `<section class="schedule-section">`: Jadwal belajar mingguan dengan tab interaktif per divisi.
  - `<section class="cta-section">`: Banner ajakan bergabung dengan dua pilihan tombol pendaftaran.
  - `<footer>`: Informasi sekretariat, kontak WhatsApp/Email, media sosial, dan hak cipta.
  - Modal Popup Formulir Pendaftaran Cepat.

### 2. `daftar.html` (Halaman Pendaftaran Khusus)
- **Fungsi**: Halaman mandiri khusus formulir registrasi calon anggota baru yang lebih mendalam.
- **Isi Konten**:
  - Kolom isian lengkap: Nama, NIM, Jurusan, Semester, Email, No. WhatsApp, Pilihan Divisi Utama, Tingkat Pengalaman Koding, dan Motivasi/Target Belajar.
  - Validasi HTML5 untuk memastikan seluruh data wajib terisi dengan benar sebelum dikirimkan.
  - Tombol kembali cepat ke beranda utama.

### 3. `css/style.css` (Lembar Gaya / Styling)
- **Fungsi**: Mengatur seluruh aspek estetika, tata letak, warna, tipografi, dan animasi visual.
- **Komponen Utama**:
  - **CSS Variables (`:root`)**: Pengaturan warna gradasi, bayangan (*box-shadow*), dan radius sudut kartu.
  - **Atribut `[data-theme="dark"]`**: Mengubah skema warna secara menyeluruh saat mode malam diaktifkan.
  - **Flexbox & CSS Grid**: Membuat tata letak kartu divisi, agenda kegiatan, dan jadwal menjadi teratur rapi.
  - **Media Queries (`@media`)**: Memastikan website tetap rapi dan nyaman dibaca di smartphone (lebar layar di bawah 768px).

### 4. `js/script.js` (Interaktivitas JavaScript)
- **Fungsi**: Menangani segala aksi dan interaksi pengguna di halaman web.
- **Modul di Dalamnya**:
  - `initTheme()`: Menangani toggle mode gelap/terang dan menyimpannya di `localStorage`.
  - `initMobileNav()`: Membuka dan menutup navigasi menu samping (*hamburger menu*) di layar smartphone.
  - `initActivityFilter()`: Menyaring kartu kegiatan berdasarkan kategori yang dipilih.
  - `initScheduleFilter()`: Menampilkan jadwal belajar sesuai divisi yang dipilih.
  - `initModal()`: Membuka/menutup pop-up pendaftaran saat tombol "Daftar Sekarang" atau tombol Escape ditekan.
  - `initForms()` & `showToast()`: Mencegah reload halaman saat form di-submit, menyimpan data simulasi ke `localStorage`, dan memunculkan notifikasi ucapan selamat yang elegan.
  - `initScrollSpy()`: Menyorot menu navbar yang aktif secara otomatis saat halaman digulir (*scrolling*).

---

## 🚀 Cara Menjalankan Website

Anda dapat menjalankan website ini dengan beberapa cara mudah:

### Cara 1: Langsung Buka di Browser (Paling Mudah)
1. Buka folder proyek di File Explorer komputer Anda:
   `C:\Users\piyozi pandaiko\OneDrive\Pictures\New folder\proyek uji coba\`
2. Klik ganda (double-click) pada berkas `index.html`.
3. Website akan otomatis terbuka di peramban web pilihan Anda (Google Chrome, Microsoft Edge, Mozilla Firefox, dll.).

### Cara 2: Menggunakan Ekstensi Live Server di VS Code (Direkomendasikan untuk Ngoding)
1. Buka folder proyek ini di **Visual Studio Code**.
2. Pasang ekstensi **Live Server** (oleh Ritwick Dey) dari menu Extensions (`Ctrl + Shift + X`).
3. Klik kanan pada berkas `index.html`, lalu pilih **"Open with Live Server"**.
4. Website akan terbuka di alamat `http://127.0.0.1:5500/index.html` dengan fitur *auto-reload* setiap kali Anda mengedit kode.

### Cara 3: Menggunakan Python HTTP Server (Melalui Terminal / PowerShell)
Jika Anda memiliki Python yang terpasang di komputer:
1. Buka terminal / PowerShell di direktori proyek ini.
2. Jalankan perintah:
   ```bash
   python -m http.server 3000
   ```
3. Buka browser dan akses alamat:
   `http://localhost:3000`

---

## 💡 Tips Kustomisasi untuk Pemula

- **Mengganti Nama UKM**: Cari teks `TECHNOVERSE` di `index.html` dan `daftar.html`, lalu ganti dengan nama UKM kampus Anda.
- **Mengubah Warna Utama**: Buka `css/style.css`, lalu ubah nilai variable `--primary: #4f46e5;` di bagian paling atas sesuai warna khas almamater Anda.
- **Menambah Jadwal / Kegiatan Baru**: Cukup salin satu blok `<div class="schedule-item">...</div>` atau `<article class="activity-card">...</div>` lalu sesuaikan teksnya.
