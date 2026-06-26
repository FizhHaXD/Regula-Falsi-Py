"""
main.py
=======
Aplikasi Desktop Metode Regula Falsi
Menggunakan CustomTkinter untuk UI modern + Matplotlib untuk grafik.

Proyek Akhir — Mata Kuliah Metode Numerik
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import sympy as sp

from regula_falsi import regula_falsi, auto_find_brackets

# ═══════════════════════════════════════════════════════════════
# Konfigurasi Tema
# ═══════════════════════════════════════════════════════════════

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Warna kustom
COLORS = {
    "bg_dark": "#0f0f1a",
    "bg_card": "#1a1a2e",
    "bg_input": "#16213e",
    "accent_blue": "#0ea5e9",
    "accent_purple": "#8b5cf6",
    "accent_green": "#10b981",
    "accent_red": "#ef4444",
    "accent_orange": "#f59e0b",
    "text_primary": "#e2e8f0",
    "text_secondary": "#94a3b8",
    "text_muted": "#64748b",
    "border": "#1e293b",
    "gradient_start": "#667eea",
    "gradient_end": "#764ba2",
    "success": "#10b981",
    "error": "#ef4444",
    "warning": "#f59e0b",
    "table_header": "#1e293b",
    "table_row_odd": "#0f172a",
    "table_row_even": "#1a1a2e",
}


class RegulaFalsiApp(ctk.CTk):
    """Aplikasi Desktop Metode Regula Falsi"""

    def __init__(self):
        super().__init__()

        # ── Window Setup ──
        self.title("📐 Metode Regula Falsi — Pencarian Akar Persamaan Non-Linier")
        self.geometry("1280x820")
        self.minsize(1100, 720)
        self.configure(fg_color=COLORS["bg_dark"])

        # ── Variabel ──
        self.result_data = None

        # ── Build UI ──
        self._build_ui()

    # ═══════════════════════════════════════════════════════════
    # UI Builder
    # ═══════════════════════════════════════════════════════════

    def _build_ui(self):
        """Membangun seluruh antarmuka pengguna."""

        # ── Header ──
        self._build_header()

        # ── Main Content Area (2 kolom) ──
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.main_frame.grid_columnconfigure(0, weight=1, minsize=360)
        self.main_frame.grid_columnconfigure(1, weight=2, minsize=600)
        self.main_frame.grid_rowconfigure(0, weight=1)

        # Kolom Kiri: Input Panel
        self._build_input_panel()

        # Kolom Kanan: Output Panel (Tabel + Grafik)
        self._build_output_panel()

    def _build_header(self):
        """Header aplikasi dengan judul dan deskripsi."""
        header = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=0, height=80)
        header.pack(fill="x", padx=0, pady=0)
        header.pack_propagate(False)

        # Container dalam header
        header_inner = ctk.CTkFrame(header, fg_color="transparent")
        header_inner.pack(fill="both", expand=True, padx=30, pady=10)

        # Judul
        title_label = ctk.CTkLabel(
            header_inner,
            text="📐  Metode Regula Falsi",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color=COLORS["accent_blue"],
        )
        title_label.pack(side="left", anchor="w")

        # Subtitle
        sub_label = ctk.CTkLabel(
            header_inner,
            text="Pencarian Akar Persamaan Non-Linier  |  Proyek Akhir Metode Numerik",
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color=COLORS["text_secondary"],
        )
        sub_label.pack(side="left", anchor="w", padx=(15, 0))

        # Tema toggle
        self.theme_var = ctk.StringVar(value="dark")
        theme_switch = ctk.CTkSwitch(
            header_inner,
            text="☀ Terang",
            variable=self.theme_var,
            onvalue="light",
            offvalue="dark",
            command=self._toggle_theme,
            font=ctk.CTkFont(size=12),
            text_color=COLORS["text_muted"],
            width=40,
        )
        theme_switch.pack(side="right", padx=10)

    def _build_input_panel(self):
        """Panel input di kolom kiri."""
        panel = ctk.CTkFrame(
            self.main_frame,
            fg_color=COLORS["bg_card"],
            corner_radius=16,
            border_width=1,
            border_color=COLORS["border"],
        )
        panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=0)

        # Scrollable area
        scroll = ctk.CTkScrollableFrame(panel, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20, pady=20)

        # ── Section Title ──
        section_title = ctk.CTkLabel(
            scroll,
            text="⚙  Parameter Input",
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color=COLORS["text_primary"],
            anchor="w",
        )
        section_title.pack(fill="x", pady=(0, 15))

        # ── f(x) Input ──
        self._make_label(scroll, "Fungsi  f(x)")
        self.entry_func = ctk.CTkEntry(
            scroll,
            placeholder_text="contoh: x**3 - 2*x - 5",
            font=ctk.CTkFont(family="Consolas", size=14),
            height=42,
            fg_color=COLORS["bg_input"],
            border_color=COLORS["accent_blue"],
            border_width=1,
            corner_radius=10,
            text_color=COLORS["text_primary"],
        )
        self.entry_func.pack(fill="x", pady=(0, 5))

        hint = ctk.CTkLabel(
            scroll,
            text="Gunakan ** untuk pangkat, sqrt() untuk akar, \nsin(), cos(), tan(), exp(), log() untuk fungsi lain",
            font=ctk.CTkFont(size=11),
            text_color=COLORS["text_muted"],
            anchor="w",
            justify="left",
        )
        hint.pack(fill="x", pady=(0, 12))

        # ── Batas Bawah (a) ──
        self._make_label(scroll, "Batas Bawah  (a)")
        self.entry_a = ctk.CTkEntry(
            scroll,
            placeholder_text="contoh: 1",
            font=ctk.CTkFont(size=14),
            height=42,
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border"],
            border_width=1,
            corner_radius=10,
            text_color=COLORS["text_primary"],
        )
        self.entry_a.pack(fill="x", pady=(0, 12))

        # ── Batas Atas (b) ──
        self._make_label(scroll, "Batas Atas  (b)")
        self.entry_b = ctk.CTkEntry(
            scroll,
            placeholder_text="contoh: 3",
            font=ctk.CTkFont(size=14),
            height=42,
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border"],
            border_width=1,
            corner_radius=10,
            text_color=COLORS["text_primary"],
        )
        self.entry_b.pack(fill="x", pady=(0, 12))

        # ── Toleransi Error ──
        self._make_label(scroll, "Toleransi Error  (ε)")
        self.entry_tol = ctk.CTkEntry(
            scroll,
            placeholder_text="contoh: 0.0001",
            font=ctk.CTkFont(size=14),
            height=42,
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border"],
            border_width=1,
            corner_radius=10,
            text_color=COLORS["text_primary"],
        )
        self.entry_tol.insert(0, "0.0001")
        self.entry_tol.pack(fill="x", pady=(0, 12))

        # ── Maks Iterasi ──
        self._make_label(scroll, "Maksimum Iterasi")
        self.entry_max = ctk.CTkEntry(
            scroll,
            placeholder_text="contoh: 100",
            font=ctk.CTkFont(size=14),
            height=42,
            fg_color=COLORS["bg_input"],
            border_color=COLORS["border"],
            border_width=1,
            corner_radius=10,
            text_color=COLORS["text_primary"],
        )
        self.entry_max.insert(0, "100")
        self.entry_max.pack(fill="x", pady=(0, 20))

        # ── Tombol Hitung ──
        self.btn_calculate = ctk.CTkButton(
            scroll,
            text="🔍  Hitung Akar",
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            height=48,
            corner_radius=12,
            fg_color=COLORS["accent_blue"],
            hover_color="#0284c7",
            command=self._on_calculate,
        )
        self.btn_calculate.pack(fill="x", pady=(0, 8))

        # ── Tombol Cari Batas Otomatis ──
        btn_auto = ctk.CTkButton(
            scroll,
            text="🔎  Cari Batas Otomatis",
            font=ctk.CTkFont(size=13, weight="bold"),
            height=42,
            corner_radius=10,
            fg_color=COLORS["accent_purple"],
            hover_color="#7c3aed",
            text_color="#ffffff",
            command=self._on_auto_detect,
        )
        btn_auto.pack(fill="x", pady=(0, 8))

        # ── Tombol Reset ──
        btn_reset = ctk.CTkButton(
            scroll,
            text="🗑  Reset",
            font=ctk.CTkFont(size=13),
            height=38,
            corner_radius=10,
            fg_color="transparent",
            hover_color=COLORS["bg_input"],
            border_width=1,
            border_color=COLORS["border"],
            text_color=COLORS["text_secondary"],
            command=self._on_reset,
        )
        btn_reset.pack(fill="x", pady=(0, 15))

        # ── Contoh Soal ──
        example_title = ctk.CTkLabel(
            scroll,
            text="📚  Contoh Soal",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=COLORS["text_secondary"],
            anchor="w",
        )
        example_title.pack(fill="x", pady=(5, 8))

        examples = [
            ("x² - 4 = 0", "x**2 - 4", "1", "3"),
            ("x³ - 2x - 5 = 0", "x**3 - 2*x - 5", "2", "3"),
            ("e^x - 3x = 0", "exp(x) - 3*x", "0", "1"),
            ("sin(x) - x/2 = 0", "sin(x) - x/2", "1", "2"),
            ("x³ - x - 1 = 0", "x**3 - x - 1", "1", "2"),
        ]

        for label, func, a_val, b_val in examples:
            btn = ctk.CTkButton(
                scroll,
                text=f"  {label}",
                font=ctk.CTkFont(family="Consolas", size=12),
                height=34,
                corner_radius=8,
                fg_color=COLORS["bg_input"],
                hover_color="#1e3a5f",
                text_color=COLORS["accent_blue"],
                anchor="w",
                command=lambda f=func, a=a_val, b=b_val: self._fill_example(f, a, b),
            )
            btn.pack(fill="x", pady=2)

        # ── Hasil ringkasan (di bawah input) ──
        self.result_label = ctk.CTkLabel(
            scroll,
            text="",
            font=ctk.CTkFont(size=12),
            text_color=COLORS["text_primary"],
            anchor="w",
            justify="left",
            wraplength=310,
        )
        self.result_label.pack(fill="x", pady=(15, 0))

    def _build_output_panel(self):
        """Panel output di kolom kanan — tab Tabel dan Grafik."""
        panel = ctk.CTkFrame(
            self.main_frame,
            fg_color=COLORS["bg_card"],
            corner_radius=16,
            border_width=1,
            border_color=COLORS["border"],
        )
        panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0), pady=0)

        # ── Tabview ──
        self.tabview = ctk.CTkTabview(
            panel,
            fg_color="transparent",
            segmented_button_fg_color=COLORS["bg_input"],
            segmented_button_selected_color=COLORS["accent_blue"],
            segmented_button_unselected_color=COLORS["bg_input"],
            segmented_button_selected_hover_color="#0284c7",
            text_color=COLORS["text_primary"],
            corner_radius=12,
        )
        self.tabview.pack(fill="both", expand=True, padx=15, pady=15)

        # Tab: Tabel Iterasi
        tab_table = self.tabview.add("📊  Tabel Iterasi")
        self._build_table_tab(tab_table)

        # Tab: Grafik
        tab_graph = self.tabview.add("📈  Grafik Fungsi")
        self._build_graph_tab(tab_graph)

        # Tab: Penjelasan Metode
        tab_info = self.tabview.add("📖  Tentang Metode")
        self._build_info_tab(tab_info)

    def _build_table_tab(self, parent):
        """Membangun tabel iterasi menggunakan Treeview."""
        # Frame pembungkus
        table_frame = ctk.CTkFrame(parent, fg_color="transparent")
        table_frame.pack(fill="both", expand=True, padx=5, pady=5)

        # Style untuk Treeview
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Custom.Treeview",
            background=COLORS["bg_dark"],
            foreground=COLORS["text_primary"],
            fieldbackground=COLORS["bg_dark"],
            borderwidth=0,
            font=("Consolas", 11),
            rowheight=32,
        )
        style.configure(
            "Custom.Treeview.Heading",
            background=COLORS["table_header"],
            foreground=COLORS["accent_blue"],
            font=("Segoe UI", 11, "bold"),
            borderwidth=0,
            relief="flat",
        )
        style.map(
            "Custom.Treeview",
            background=[("selected", COLORS["accent_blue"])],
            foreground=[("selected", "#ffffff")],
        )
        style.map(
            "Custom.Treeview.Heading",
            background=[("active", COLORS["accent_blue"])],
        )

        # Columns
        columns = ("iter", "a", "b", "c", "fa", "fb", "fc", "error")
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Custom.Treeview",
        )

        # Heading config
        headings = {
            "iter": ("Iterasi", 65),
            "a": ("a", 100),
            "b": ("b", 100),
            "c": ("c (Tebakan)", 120),
            "fa": ("f(a)", 100),
            "fb": ("f(b)", 100),
            "fc": ("f(c)", 100),
            "error": ("Error |f(c)|", 100),
        }
        for col, (text, width) in headings.items():
            self.tree.heading(col, text=text, anchor="center")
            self.tree.column(col, width=width, anchor="center", minwidth=60)

        # Scrollbars
        y_scroll = ctk.CTkScrollbar(table_frame, command=self.tree.yview)
        x_scroll = ctk.CTkScrollbar(table_frame, command=self.tree.xview, orientation="horizontal")
        self.tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        # Layout
        self.tree.pack(side="left", fill="both", expand=True)
        y_scroll.pack(side="right", fill="y")

        # Tag warna untuk baris ganjil/genap
        self.tree.tag_configure("odd", background=COLORS["table_row_odd"])
        self.tree.tag_configure("even", background=COLORS["table_row_even"])
        self.tree.tag_configure("converged", background="#064e3b", foreground=COLORS["accent_green"])

    def _build_graph_tab(self, parent):
        """Membangun area grafik Matplotlib."""
        self.graph_frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.graph_frame.pack(fill="both", expand=True, padx=5, pady=5)

        # Placeholder text
        self.graph_placeholder = ctk.CTkLabel(
            self.graph_frame,
            text="📈  Grafik akan muncul di sini setelah perhitungan.\n\n"
                 "Masukkan fungsi dan parameter, lalu tekan 'Hitung Akar'.",
            font=ctk.CTkFont(size=14),
            text_color=COLORS["text_muted"],
        )
        self.graph_placeholder.pack(expand=True)

    def _build_info_tab(self, parent):
        """Tab penjelasan tentang metode Regula Falsi."""
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=10, pady=10)

        info_text = """
📖  METODE REGULA FALSI (False Position Method)
══════════════════════════════════════════════

Metode Regula Falsi adalah metode numerik untuk mencari 
akar persamaan non-linier f(x) = 0. Metode ini termasuk 
dalam kategori metode tertutup (bracketing method).


🔷  PRINSIP DASAR
─────────────────────────────────────────────
Metode ini menggunakan dua titik awal, a dan b, yang 
mengapit akar (artinya f(a) × f(b) < 0). Kemudian 
ditarik garis lurus antara titik (a, f(a)) dan (b, f(b)), 
dan titik potong garis tersebut dengan sumbu-x diambil 
sebagai tebakan akar baru (c).


🔷  RUMUS
─────────────────────────────────────────────
         a · f(b) - b · f(a)
  c  =  ─────────────────────
            f(b) - f(a)

  Atau equivalen:

                     f(a) · (b - a)
  c  =  a  -  ─────────────────────
                   f(b) - f(a)


🔷  LANGKAH-LANGKAH ALGORITMA
─────────────────────────────────────────────
1. Tentukan interval awal [a, b] dimana f(a)·f(b) < 0
2. Hitung titik c menggunakan rumus di atas
3. Evaluasi f(c)
4. Jika |f(c)| < toleransi → c adalah akar, SELESAI
5. Jika f(a) · f(c) < 0 → akar di interval [a, c],
   maka b = c
6. Jika f(a) · f(c) > 0 → akar di interval [c, b],
   maka a = c
7. Ulangi dari langkah 2


🔷  KELEBIHAN
─────────────────────────────────────────────
✅  Selalu konvergen (jika syarat awal terpenuhi)
✅  Lebih cepat dari metode Biseksi
✅  Mudah dipahami dan diimplementasikan
✅  Tidak memerlukan turunan fungsi


🔷  KEKURANGAN
─────────────────────────────────────────────
⚠️  Membutuhkan dua tebakan awal yang mengapit akar
⚠️  Konvergensi bisa lambat jika fungsi sangat melengkung 
    (kurva satu sisi mendominasi)
⚠️  Lebih lambat dari metode Newton-Raphson


🔷  PERBEDAAN DENGAN METODE BISEKSI
─────────────────────────────────────────────
•  Biseksi    → Selalu membagi interval tepat di tengah
•  Regula Falsi → Membagi interval berdasarkan interpolasi 
   linier, sehingga titik tebakan lebih mendekati akar 
   yang sebenarnya
"""

        info_label = ctk.CTkLabel(
            scroll,
            text=info_text,
            font=ctk.CTkFont(family="Consolas", size=12),
            text_color=COLORS["text_primary"],
            anchor="nw",
            justify="left",
        )
        info_label.pack(fill="x", expand=True)

    # ═══════════════════════════════════════════════════════════
    # Helpers
    # ═══════════════════════════════════════════════════════════

    def _make_label(self, parent, text):
        """Membuat label standar untuk input field."""
        label = ctk.CTkLabel(
            parent,
            text=text,
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color=COLORS["text_secondary"],
            anchor="w",
        )
        label.pack(fill="x", pady=(0, 4))
        return label

    def _fill_example(self, func, a, b):
        """Mengisi input dengan contoh soal."""
        self.entry_func.delete(0, "end")
        self.entry_func.insert(0, func)
        self.entry_a.delete(0, "end")
        self.entry_a.insert(0, a)
        self.entry_b.delete(0, "end")
        self.entry_b.insert(0, b)

    def _toggle_theme(self):
        """Toggle antara dark dan light mode."""
        mode = self.theme_var.get()
        ctk.set_appearance_mode(mode)

    def _on_auto_detect(self):
        """Handler saat tombol Cari Batas Otomatis ditekan."""
        func_str = self.entry_func.get().strip()

        if not func_str:
            self._show_error("Masukkan fungsi f(x) terlebih dahulu!")
            return

        # Tampilkan pesan "sedang mencari..."
        self.result_label.configure(
            text="🔍  Sedang mencari interval yang mengapit akar...",
            text_color=COLORS["accent_blue"],
        )
        self.update_idletasks()

        # Jalankan auto-detection
        result = auto_find_brackets(func_str)

        if result["found"]:
            # Ambil interval pertama yang ditemukan
            a, b = result["brackets"][0]

            # Isi otomatis ke input fields
            self.entry_a.delete(0, "end")
            self.entry_a.insert(0, str(a))
            self.entry_b.delete(0, "end")
            self.entry_b.insert(0, str(b))

            # Tampilkan pesan sukses
            self.result_label.configure(
                text=result["message"],
                text_color=COLORS["success"],
            )
        else:
            # Tidak ditemukan
            self.result_label.configure(
                text=result["message"],
                text_color=COLORS["error"],
            )

    def _on_calculate(self):
        """Handler saat tombol Hitung ditekan."""
        # Validasi input
        func_str = self.entry_func.get().strip()
        a_str = self.entry_a.get().strip()
        b_str = self.entry_b.get().strip()
        tol_str = self.entry_tol.get().strip()
        max_str = self.entry_max.get().strip()

        if not func_str:
            self._show_error("Fungsi f(x) tidak boleh kosong!")
            return
        if not a_str or not b_str:
            self._show_error("Batas a dan b harus diisi!")
            return

        try:
            a = float(a_str)
            b = float(b_str)
        except ValueError:
            self._show_error("Batas a dan b harus berupa angka!")
            return

        try:
            tol = float(tol_str) if tol_str else 0.0001
        except ValueError:
            self._show_error("Toleransi harus berupa angka!")
            return

        try:
            max_iter = int(max_str) if max_str else 100
        except ValueError:
            self._show_error("Maksimum iterasi harus bilangan bulat!")
            return

        if a >= b:
            self._show_error("Batas bawah (a) harus lebih kecil dari batas atas (b)!")
            return

        # Jalankan algoritma
        result = regula_falsi(func_str, a, b, tol, max_iter)
        self.result_data = result

        # Tampilkan hasil
        self._display_result(result)
        self._display_table(result["iterations"], result["converged"])
        self._display_graph(func_str, a, b, result)

    def _on_reset(self):
        """Reset semua input dan output."""
        self.entry_func.delete(0, "end")
        self.entry_a.delete(0, "end")
        self.entry_b.delete(0, "end")
        self.entry_tol.delete(0, "end")
        self.entry_tol.insert(0, "0.0001")
        self.entry_max.delete(0, "end")
        self.entry_max.insert(0, "100")
        self.result_label.configure(text="", text_color=COLORS["text_primary"])

        # Clear tabel
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Clear grafik
        for widget in self.graph_frame.winfo_children():
            widget.destroy()
        self.graph_placeholder = ctk.CTkLabel(
            self.graph_frame,
            text="📈  Grafik akan muncul di sini setelah perhitungan.\n\n"
                 "Masukkan fungsi dan parameter, lalu tekan 'Hitung Akar'.",
            font=ctk.CTkFont(size=14),
            text_color=COLORS["text_muted"],
        )
        self.graph_placeholder.pack(expand=True)

        self.result_data = None

    def _show_error(self, msg):
        """Menampilkan pesan error di result label."""
        self.result_label.configure(
            text=f"❌  {msg}",
            text_color=COLORS["error"],
        )

    def _display_result(self, result):
        """Menampilkan ringkasan hasil di panel input."""
        color = COLORS["success"] if result["converged"] else COLORS["warning"]
        self.result_label.configure(text=result["message"], text_color=color)

    def _display_table(self, iterations, converged):
        """Mengisi tabel iterasi."""
        # Clear existing
        for item in self.tree.get_children():
            self.tree.delete(item)

        for i, row in enumerate(iterations):
            tag = "odd" if i % 2 == 0 else "even"
            # Baris terakhir jika konvergen
            if converged and i == len(iterations) - 1:
                tag = "converged"

            values = (
                row["iterasi"],
                f"{row['a']:.8f}",
                f"{row['b']:.8f}",
                f"{row['c']:.8f}",
                f"{row['f(a)']:.8f}",
                f"{row['f(b)']:.8f}",
                f"{row['f(c)']:.8f}",
                f"{row['error']:.2e}",
            )
            self.tree.insert("", "end", values=values, tags=(tag,))

        # Pindah ke tab tabel
        self.tabview.set("📊  Tabel Iterasi")

    def _display_graph(self, func_str, a_orig, b_orig, result):
        """Menampilkan grafik fungsi dan proses Regula Falsi."""
        # Clear grafik lama
        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        # Setup figure
        fig = Figure(figsize=(8, 5), dpi=100, facecolor=COLORS["bg_dark"])
        ax = fig.add_subplot(111)
        ax.set_facecolor(COLORS["bg_dark"])

        # Parse fungsi
        x_sym = sp.Symbol('x')
        try:
            expr = sp.sympify(func_str)
            f = sp.lambdify(x_sym, expr, modules=["numpy"])
        except Exception:
            return

        # Hitung rentang x yang lebih luas untuk grafik
        margin = (b_orig - a_orig) * 0.5
        x_min = a_orig - margin
        x_max = b_orig + margin
        x_vals = np.linspace(x_min, x_max, 500)

        try:
            y_vals = f(x_vals)
            # Ganti inf/nan untuk mencegah crash
            y_vals = np.where(np.isfinite(y_vals), y_vals, np.nan)
        except Exception:
            return

        # Plot kurva f(x)
        ax.plot(x_vals, y_vals, color=COLORS["accent_blue"], linewidth=2.5,
                label=f"f(x) = {func_str}", zorder=3)

        # Plot garis y = 0
        ax.axhline(y=0, color=COLORS["text_muted"], linewidth=0.8, linestyle="--", alpha=0.6)

        # Plot interval awal
        ax.axvline(x=a_orig, color=COLORS["accent_orange"], linewidth=1, linestyle=":",
                   alpha=0.7, label=f"a = {a_orig}")
        ax.axvline(x=b_orig, color=COLORS["accent_purple"], linewidth=1, linestyle=":",
                   alpha=0.7, label=f"b = {b_orig}")

        # Plot titik-titik iterasi (c values)
        iterations = result["iterations"]
        if iterations:
            c_vals = [it["c"] for it in iterations]
            fc_vals = [it["f(c)"] for it in iterations]

            # Plot semua titik iterasi
            ax.scatter(c_vals, fc_vals, color=COLORS["accent_orange"],
                       s=40, zorder=5, alpha=0.6, label="Titik iterasi")

            # Highlight titik akhir (akar)
            if result["converged"] and result["root"] is not None:
                ax.scatter([result["root"]], [0], color=COLORS["accent_green"],
                           s=150, zorder=6, marker="*", edgecolors="white",
                           linewidth=1.5, label=f"Akar ≈ {result['root']:.6f}")

        # Styling sumbu
        ax.set_xlabel("x", fontsize=12, color=COLORS["text_primary"], fontweight="bold")
        ax.set_ylabel("f(x)", fontsize=12, color=COLORS["text_primary"], fontweight="bold")
        ax.set_title(f"Grafik  f(x) = {func_str}", fontsize=14,
                     color=COLORS["accent_blue"], fontweight="bold", pad=15)

        ax.tick_params(colors=COLORS["text_secondary"], labelsize=10)
        ax.spines["bottom"].set_color(COLORS["border"])
        ax.spines["left"].set_color(COLORS["border"])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.legend(loc="best", fontsize=9, facecolor=COLORS["bg_card"],
                  edgecolor=COLORS["border"], labelcolor=COLORS["text_primary"])

        ax.grid(True, alpha=0.15, color=COLORS["text_muted"])

        fig.tight_layout(pad=2)

        # Embed di Tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)


# ═══════════════════════════════════════════════════════════════
# Entry Point
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    app = RegulaFalsiApp()
    app.mainloop()
