# 📐 Aplikasi Desktop Metode Regula Falsi

Aplikasi desktop untuk menyelesaikan pencarian akar persamaan non-linier menggunakan **Metode Regula Falsi** (False Position Method).  
Dibuat sebagai **Proyek Akhir Mata Kuliah Metode Numerik**.

---

## 📸 Fitur Utama

| Fitur | Keterangan |
|-------|------------|
| 🔍 **Hitung Akar** | Menjalankan algoritma Regula Falsi dengan input fungsi, batas, dan toleransi |
| 🔎 **Cari Batas Otomatis** | Mendeteksi interval [a, b] secara otomatis dari fungsi yang dimasukkan |
| 📊 **Tabel Iterasi** | Menampilkan langkah-langkah iterasi (a, b, c, f(a), f(b), f(c), error) |
| 📈 **Grafik Fungsi** | Visualisasi kurva f(x) dan titik akar menggunakan Matplotlib |
| 📖 **Penjelasan Metode** | Tab edukasi tentang prinsip dasar metode Regula Falsi |
| 🌙 **Dark/Light Mode** | Toggle antara tema gelap dan terang |
| 📚 **Contoh Soal** | 5 contoh soal siap pakai dengan satu klik |

---

## 🛠️ Teknologi yang Digunakan

- **Python 3.8+** — Bahasa pemrograman utama
- **CustomTkinter** — Framework UI desktop modern (dark mode support)
- **SymPy** — Library untuk parsing ekspresi matematika
- **Matplotlib** — Library untuk menggambar grafik fungsi
- **NumPy** — Library untuk komputasi numerik

---

## 📥 Instalasi & Cara Menjalankan

### Prasyarat

Pastikan **Python 3.8 atau lebih baru** sudah terinstal di komputer Anda.  
Cek dengan perintah:

```powershell
python --version
```

Jika belum terinstal, download dari [python.org](https://www.python.org/downloads/).

---

### Langkah 1: Clone / Download Proyek

Download atau clone folder proyek ini ke komputer Anda.

```powershell
cd c:\laragon\www\Regula_Falsi
```

---

### Langkah 2: Buat Virtual Environment

Virtual environment mengisolasi library proyek agar tidak bentrok dengan proyek Python lainnya.

```powershell
python -m venv venv
```

> **Catatan:** Perintah ini hanya perlu dijalankan **satu kali** saat pertama kali setup.

---

### Langkah 3: Aktifkan Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.\venv\Scripts\activate.bat
```

Setelah aktivasi berhasil, Anda akan melihat tanda `(venv)` di awal prompt terminal:
```
(venv) PS C:\laragon\www\Regula_Falsi>
```

> ⚠️ **Jika muncul error "Execution Policy"** di PowerShell, jalankan perintah ini terlebih dahulu:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

---

### Langkah 4: Instal Library yang Dibutuhkan

```powershell
pip install -r requirements.txt
```

Library yang akan terinstal:
| Library | Versi | Fungsi |
|---------|-------|--------|
| `customtkinter` | ≥ 5.2.0 | Framework UI desktop modern |
| `sympy` | ≥ 1.12 | Parsing ekspresi matematika |
| `matplotlib` | ≥ 3.8.0 | Grafik dan visualisasi |

> **Catatan:** Perintah ini hanya perlu dijalankan **satu kali** saat pertama kali setup.

---

### Langkah 5: Jalankan Aplikasi

```powershell
python main.py
```

Aplikasi akan terbuka sebagai jendela desktop.

---

### Alternatif: Jalankan Tanpa Aktivasi venv

Jika Anda tidak ingin mengaktifkan virtual environment setiap kali, bisa langsung menjalankan:

```powershell
.\venv\Scripts\python.exe main.py
```

---

## 🚀 Cara Penggunaan

### Cara Cepat (Contoh Soal)
1. Klik salah satu tombol **Contoh Soal** di panel kiri
2. Klik tombol **🔍 Hitung Akar**
3. Lihat hasil di tab **📊 Tabel Iterasi** dan **📈 Grafik Fungsi**

### Cara Manual (Input Sendiri)
1. Masukkan fungsi f(x) di kotak input, contoh: `x**3 - 2*x - 5`
2. Masukkan batas bawah (a) dan batas atas (b)
3. Atur toleransi error (default: `0.0001`)
4. Atur maksimum iterasi (default: `100`)
5. Klik **🔍 Hitung Akar**

### Cara Otomatis (Tanpa Menebak Batas)
1. Masukkan fungsi f(x) saja
2. Klik tombol **🔎 Cari Batas Otomatis** (ungu)
3. Nilai a dan b akan terisi otomatis
4. Klik **🔍 Hitung Akar**

---

## 📝 Format Penulisan Fungsi

| Operasi | Penulisan | Contoh |
|---------|-----------|--------|
| Penjumlahan | `+` | `x + 5` |
| Pengurangan | `-` | `x - 3` |
| Perkalian | `*` | `2*x` |
| Pembagian | `/` | `x/2` |
| Pangkat | `**` | `x**3` (x³) |
| Akar kuadrat | `sqrt()` | `sqrt(x)` |
| Sinus | `sin()` | `sin(x)` |
| Cosinus | `cos()` | `cos(x)` |
| Tangen | `tan()` | `tan(x)` |
| Eksponensial | `exp()` | `exp(x)` (eˣ) |
| Logaritma natural | `log()` | `log(x)` (ln x) |
| Pi | `pi` | `sin(pi*x)` |
| Euler | `E` | `E**x` |

### Contoh Penulisan Soal

| Soal Matematika | Penulisan di Aplikasi |
|-----------------|----------------------|
| x² - 4 = 0 | `x**2 - 4` |
| x³ - 2x - 5 = 0 | `x**3 - 2*x - 5` |
| eˣ - 3x = 0 | `exp(x) - 3*x` |
| sin(x) - x/2 = 0 | `sin(x) - x/2` |
| cos(x) - xeˣ = 0 | `cos(x) - x*exp(x)` |

---

## 📁 Struktur Proyek

```
Regula_Falsi/
├── venv/                  # Virtual environment (dibuat otomatis)
├── main.py                # Aplikasi utama (UI + Grafik)
├── regula_falsi.py        # Modul algoritma Regula Falsi
├── requirements.txt       # Daftar library yang dibutuhkan
└── README.md              # Dokumentasi ini
```

---

## 🧮 Tentang Metode Regula Falsi

**Metode Regula Falsi** (False Position Method) adalah metode numerik tertutup (*bracketing method*) untuk mencari akar persamaan non-linier f(x) = 0.

### Rumus:
```
         a · f(b) - b · f(a)
  c  =  ─────────────────────
            f(b) - f(a)
```

### Syarat:
- Harus ada dua tebakan awal `a` dan `b` dimana `f(a) × f(b) < 0` (berbeda tanda)

### Langkah Algoritma:
1. Tentukan interval awal [a, b] dimana f(a)·f(b) < 0
2. Hitung titik c menggunakan rumus di atas
3. Evaluasi f(c)
4. Jika |f(c)| < toleransi → c adalah akar, **SELESAI**
5. Jika f(a) · f(c) < 0 → akar di [a, c], maka b = c
6. Jika f(a) · f(c) > 0 → akar di [c, b], maka a = c
7. Ulangi dari langkah 2
