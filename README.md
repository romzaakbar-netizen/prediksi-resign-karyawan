🏢 TalentGuard - HR Analytics & Retention System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-High%20Performance-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/AI-Random%20Forest-orange?style=for-the-badge&logo=scikit-learn&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/UI-Corporate%20Dashboard-38bdf8?style=for-the-badge&logo=tailwindcss&logoColor=white)

TalentGuard adalah sistem kecerdasan buatan (AI) yang dirancang untuk membantu departemen Human Resources (HR) dalam memprediksi potensi pengunduran diri karyawan (Employee Attrition).



📋 Latar Belakang Project
Tingginya angka turnover (karyawan keluar-masuk) dapat merugikan perusahaan dari segi biaya rekrutmen dan produktivitas. Sistem ini menggunakan Machine Learning untuk menganalisis pola data historis karyawan dan mendeteksi tanda-tanda ketidakpuasan atau risiko resign sejak dini.

 ✨ Fitur Unggulan
 🔍 AI Risk Assessment: Memprediksi apakah karyawan berisiko "High Risk (Resign)" atau "Low Risk (Stable)".
 💰 Smart Currency Converter: Input gaji dalam format Rupiah (IDR) yang otomatis dikonversi ke skala model data global.
 📊 Corporate Dashboard: Antarmuka modern, bersih, dan profesional ala software HR Enterprise.
 🚀 Real-time Analysis: Hasil prediksi keluar instan tanpa loading lama.



 🛠️ Teknologi (Tech Stack)
 Core Logic: Python 3.10+
 Machine Learning: Scikit-Learn (Algoritma Random Forest Classifier)
 Backend API: FastAPI & Uvicorn
 Frontend UI: HTML5, Modern JavaScript, Tailwind CSS (CDN)
 Dataset: IBM HR Analytics Employee Attrition

 🚀 Panduan Instalasi & Penggunaan

Ikuti langkah-langkah berikut untuk menjalankan aplikasi di komputer lokal:

 1. Persiapan Environment

Disarankan menggunakan Virtual Environment agar library tidak bentrok.

bash
 Buat Environment (Windows)
python -m venv .venv

 Aktifkan Environment
.\.venv\Scripts\activate



 2. Install Library

Install paket Python yang dibutuhkan:

bash
pip install pandas scikit-learn fastapi uvicorn pydantic



 3. Training Model (Wajib di Awal)

Sebelum aplikasi bisa digunakan, kita harus melatih AI dengan data historis.

bash
python train.py



Tunggu hingga muncul pesan: "Model disimpan sebagai 'hr_model.pkl'"

 4. Jalankan Server

Aktifkan backend server FastAPI:

bash
python -m uvicorn main:app --reload



Server akan berjalan di `http://127.0.0.1:8000`

 5. Buka Aplikasi

Buka file `index.html` menggunakan browser (Chrome/Edge/Firefox).

1. Isi data profil karyawan (Usia, Status Nikah, dll).
2. Isi data kompensasi (Gaji dalam Rupiah).
3. Klik tombol "JALANKAN ANALISIS".
