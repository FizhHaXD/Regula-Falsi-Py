"""
regula_falsi.py
===============
Modul algoritma Metode Regula Falsi (False Position Method)
untuk mencari akar persamaan non-linier f(x) = 0.

Metode ini menggunakan pendekatan interpolasi linier antara
dua titik (a, f(a)) dan (b, f(b)) yang mengapit akar,
kemudian mencari titik potong garis tersebut dengan sumbu-x.

Rumus:
    c = a - f(a) * (b - a) / (f(b) - f(a))

Syarat awal: f(a) * f(b) < 0  (tanda berbeda, mengapit akar)
"""

import sympy as sp


def regula_falsi(expr_str: str, a: float, b: float, tol: float = 1e-6, max_iter: int = 100):
    """
    Menjalankan algoritma Regula Falsi untuk menemukan akar dari f(x) = 0.

    Parameters
    ----------
    expr_str : str
        String ekspresi matematika, contoh: "x**3 - 2*x - 5"
    a : float
        Batas bawah interval
    b : float
        Batas atas interval
    tol : float
        Toleransi error (default: 1e-6)
    max_iter : int
        Jumlah iterasi maksimum (default: 100)

    Returns
    -------
    dict
        {
            "root": float | None,       # Nilai akar yang ditemukan
            "iterations": list[dict],    # Data setiap iterasi
            "converged": bool,           # Apakah konvergen
            "message": str               # Pesan hasil
        }
    """

    x = sp.Symbol('x')

    # Parse ekspresi string menjadi ekspresi SymPy
    try:
        expr = sp.sympify(expr_str)
    except (sp.SympifyError, SyntaxError, TypeError) as e:
        return {
            "root": None,
            "iterations": [],
            "converged": False,
            "message": f"Error: Ekspresi tidak valid — {e}"
        }

    # Buat fungsi numerik dari ekspresi simbolik
    f = sp.lambdify(x, expr, modules=["math"])

    # Evaluasi f(a) dan f(b)
    try:
        fa = f(a)
        fb = f(b)
    except Exception as e:
        return {
            "root": None,
            "iterations": [],
            "converged": False,
            "message": f"Error: Tidak bisa mengevaluasi fungsi — {e}"
        }

    # Periksa syarat awal: f(a) * f(b) < 0
    if fa * fb > 0:
        return {
            "root": None,
            "iterations": [],
            "converged": False,
            "message": (
                f"Error: f(a) dan f(b) harus berbeda tanda!\n"
                f"f({a}) = {fa:.6f}, f({b}) = {fb:.6f}\n"
                f"f(a) × f(b) = {fa * fb:.6f} > 0\n"
                f"Silakan pilih interval [a, b] yang mengapit akar."
            )
        }

    if fa * fb == 0:
        # Salah satu sudah tepat di akar
        root = a if fa == 0 else b
        return {
            "root": root,
            "iterations": [],
            "converged": True,
            "message": f"Akar sudah tepat ditemukan di x = {root}"
        }

    iterations = []

    for i in range(1, max_iter + 1):
        # Hitung titik potong (Rumus Regula Falsi)
        c = a - fa * (b - a) / (fb - fa)
        fc = f(c)

        # Hitung error relatif (|f(c)| sebagai ukuran error)
        error = abs(fc)

        # Simpan data iterasi
        iteration_data = {
            "iterasi": i,
            "a": round(a, 10),
            "b": round(b, 10),
            "c": round(c, 10),
            "f(a)": round(fa, 10),
            "f(b)": round(fb, 10),
            "f(c)": round(fc, 10),
            "error": round(error, 10),
        }
        iterations.append(iteration_data)

        # Cek konvergensi
        if error < tol:
            return {
                "root": c,
                "iterations": iterations,
                "converged": True,
                "message": (
                    f"✅ Akar ditemukan!\n"
                    f"x = {c:.10f}\n"
                    f"f(x) = {fc:.2e}\n"
                    f"Jumlah iterasi: {i}\n"
                    f"Error: {error:.2e} < {tol:.2e}"
                )
            }

        # Update interval
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

    # Tidak konvergen dalam max_iter iterasi
    return {
        "root": c,
        "iterations": iterations,
        "converged": False,
        "message": (
            f"⚠️ Tidak konvergen dalam {max_iter} iterasi.\n"
            f"Tebakan terakhir: x = {c:.10f}\n"
            f"f(x) = {fc:.2e}\n"
            f"Error terakhir: {error:.2e}\n"
            f"Coba tingkatkan jumlah iterasi atau perkecil interval."
        )
    }

def auto_find_brackets(expr_str: str, scan_min: float = -100, scan_max: float = 100, step: float = 0.5):
    """
    Mencari interval [a, b] secara otomatis dimana f(a) * f(b) < 0.
    Melakukan scanning dari scan_min hingga scan_max dengan langkah 'step'.

    Parameters
    ----------
    expr_str : str
        String ekspresi matematika
    scan_min : float
        Batas awal scanning (default: -100)
    scan_max : float
        Batas akhir scanning (default: 100)
    step : float
        Ukuran langkah scanning (default: 0.5)

    Returns
    -------
    dict
        {
            "found": bool,
            "brackets": list[tuple],  # Daftar semua interval yang ditemukan
            "message": str
        }
    """
    x = sp.Symbol('x')

    try:
        expr = sp.sympify(expr_str)
    except (sp.SympifyError, SyntaxError, TypeError) as e:
        return {
            "found": False,
            "brackets": [],
            "message": f"Error: Ekspresi tidak valid — {e}"
        }

    f = sp.lambdify(x, expr, modules=["math"])

    brackets = []
    current = scan_min

    # Evaluasi titik pertama
    try:
        prev_val = f(current)
    except Exception:
        prev_val = None

    prev_x = current
    current += step

    while current <= scan_max:
        try:
            curr_val = f(current)
        except Exception:
            curr_val = None
            current += step
            prev_val = None
            prev_x = current - step
            continue

        # Cek apakah tanda berubah (mengapit akar)
        if prev_val is not None and curr_val is not None:
            if prev_val * curr_val < 0:
                brackets.append((round(prev_x, 6), round(current, 6)))

        prev_val = curr_val
        prev_x = current
        current += step

    if brackets:
        msg_parts = [f"✅ Ditemukan {len(brackets)} interval yang mengapit akar:"]
        for i, (a, b) in enumerate(brackets, 1):
            try:
                fa = f(a)
                fb = f(b)
                msg_parts.append(
                    f"  [{i}] a = {a}, b = {b}  →  f(a) = {fa:.4f}, f(b) = {fb:.4f}"
                )
            except Exception:
                msg_parts.append(f"  [{i}] a = {a}, b = {b}")
        msg_parts.append(f"\nInterval pertama dipilih: [{brackets[0][0]}, {brackets[0][1]}]")

        return {
            "found": True,
            "brackets": brackets,
            "message": "\n".join(msg_parts)
        }
    else:
        return {
            "found": False,
            "brackets": [],
            "message": (
                f"❌ Tidak ditemukan interval yang mengapit akar\n"
                f"dalam rentang [{scan_min}, {scan_max}].\n\n"
                f"Kemungkinan:\n"
                f"• Fungsi tidak memiliki akar riil\n"
                f"• Akar berada di luar rentang scanning\n"
                f"• Coba perluas rentang atau perkecil langkah"
            )
        }


# ——— Untuk testing langsung ———
if __name__ == "__main__":
    result = regula_falsi("x**2 - 4", 1, 3, tol=0.0001, max_iter=50)
    print(result["message"])
    print(f"\nJumlah iterasi: {len(result['iterations'])}")
    for row in result["iterations"]:
        print(row)

