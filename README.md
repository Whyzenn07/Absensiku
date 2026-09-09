<p align="center">
  <h1 align="center">📱 AbsensiKu</h1>
  <p align="center">
    <strong>Sistem Presensi & Manajemen Absensi Perkuliahan Berbasis QR Code Dinamis & Progressive Web App (PWA)</strong>
  </p>
  <p align="center">
    <a href="https://absensiku-whyzenn07s-projects.vercel.app" target="_blank">
      <img src="https://img.shields.io/badge/🌐_LIVE_DEMO-ONLINE-success?style=for-the-badge&logo=vercel" alt="Live Demo">
    </a>
    <a href="https://github.com/Whyzenn07/Absensiku" target="_blank">
      <img src="https://img.shields.io/badge/GitHub-Repository-blue?style=for-the-badge&logo=github" alt="GitHub Repo">
    </a>
    <a href="https://laravel.com" target="_blank">
      <img src="https://img.shields.io/badge/Laravel-11.x-FF2D20?style=for-the-badge&logo=laravel" alt="Laravel 11">
    </a>
    <a href="https://tailwindcss.com" target="_blank">
      <img src="https://img.shields.io/badge/TailwindCSS-v4-06B6D4?style=for-the-badge&logo=tailwindcss" alt="Tailwind CSS">
    </a>
  </p>
</p>

---

## 🌐 Akses Online (Live URL)

Aplikasi **AbsensiKu** telah di-deploy dan dapat diakses secara langsung online melalui tautan berikut:

### 👉 **[https://absensiku-whyzenn07s-projects.vercel.app](https://absensiku-whyzenn07s-projects.vercel.app)**

> [!TIP]
> **Progressive Web App (PWA) Support:**
> Aplikasi ini dapat diinstal langsung di perangkat smartphone (Android/iOS) atau desktop (Google Chrome / Edge) seperti aplikasi native dengan menekan tombol **"Install App"** pada browser.

---

## 🔑 Akun Demo Pengujian

Gunakan akun berikut untuk mencoba fitur-fitur pada aplikasi:

| Role | Email | Password | Deskripsi Akses |
| :--- | :--- | :--- | :--- |
| **Admin / Dosen** | `admin@gmail.com` | `password` | Membuat sesi kelas, generate QR Code absensi dinamis, rekapitulasi kehadiran, kelola data master (prodi, kelas, matakuliah, jadwal). |
| **Mahasiswa** | `neilsyaputri@student.telkom.ac.id` | `password` | Melakukan scan QR presensi, melihat status kehadiran, dan riwayat absensi perkuliahan. |

---

## ✨ Fitur Unggulan

- ⚡ **QR Code Presensi Dinamis**: Dosen dapat mengaktifkan sesi kelas dengan QR Code berdurasi otomatis (countdown timer) untuk mencegah kecurangan absensi.
- 📱 **PWA (Progressive Web App)**: Dilengkapi Service Worker, Web App Manifest, dan banner install agar mudah digunakan layaknya aplikasi mobile native.
- 👥 **Role & Permission Management**: Hak akses terpisah antara Admin/Dosen dan Mahasiswa.
- 📚 **Manajemen Data Akademik**:
  - Program Studi (Prodi)
  - Kelas & Mahasiswa
  - Mata Kuliah & Dosen Pengampu
  - Jadwal Perkuliahan
- 📊 **Rekapitulasi Kehadiran**: Laporan kehadiran mahasiswa per sesi dan per mata kuliah.
- ☁️ **Serverless & Cloud Deployment**: Konfigurasi serverless siap pakai di Vercel dengan database SQLite terintegrasi dan dukungan MySQL.

---

## 🛠️ Tech Stack

- **Backend**: [Laravel 11](https://laravel.com) (PHP 8.2+)
- **Frontend**: Blade Templates, [Tailwind CSS v4](https://tailwindcss.com), [Vite](https://vitejs.dev)
- **Database**: SQLite (Serverless) / MySQL
- **PWA**: Web App Manifest & Service Worker
- **Deployment Platform**: [Vercel](https://vercel.com) (Serverless PHP Runtime)

---

## 💻 Panduan Menjalankan di Lokal (Local Development)

Jika ingin menjalankan project ini di komputer lokal:

### 1. Clone Repository
```bash
git clone https://github.com/Whyzenn07/Absensiku.git
cd Absensiku
```

### 2. Install Dependensi PHP & Node.js
```bash
composer install
npm install
```

### 3. Konfigurasi Environment File
```bash
cp .env.example .env
php artisan key:generate
```

### 4. Setup Database & Seeder
```bash
# Buat file database SQLite jika menggunakan sqlite
touch database/database.sqlite

# Jalankan migration dan seed data awal
php artisan migrate --seed
# Atau seed cepat untuk SQLite:
node scripts/seed-sqlite.mjs
```

### 5. Build Asset Frontend
```bash
npm run build
# Atau untuk mode development:
npm run dev
```

### 6. Jalankan Local Server
```bash
php artisan serve
```
Akses aplikasi melalui browser di `http://127.0.0.1:8000`.

---

## 👤 Author

- **Wahyu Argo Mulyo** - [@Whyzenn07](https://github.com/Whyzenn07)
- Repository: [Whyzenn07/Absensiku](https://github.com/Whyzenn07/Absensiku)

---

## 📄 Lisensi

Proyek ini dilisensikan di bawah [MIT License](LICENSE).
