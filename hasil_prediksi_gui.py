import tkinter as tk
from tkinter import font, messagebox
import numpy as np
import joblib

# ==================================================
# LOAD MODEL & SCALER
# ==================================================
try:
    model = joblib.load("model_rf.pkl")
    scaler = joblib.load("scaler.pkl")
    print("✅ Model dan scaler berhasil dimuat.")
except Exception as e:
    print("❌ GAGAL MEMUAT MODEL / SCALER:", e)
    model = None
    scaler = None


# ==================================================
# CLASS HASIL PREDIKSI
# ==================================================
class PredictionResult:
    def __init__(self, root, data_input):
        self.root = root
        self.data_input = data_input

        # WARNA & FONT
        self.PRIMARY_COLOR = '#6a0dad'
        self.BG_COLOR = '#f4f4f9'
        self.ENTRY_BG = '#ffffff'

        self.title_font = font.Font(family="Arial", size=24, weight="bold")
        self.content_font = font.Font(family="Arial", size=12)

        self.tampilkan_jendela()

    # ==================================================
    # PREDIKSI ML (0 / 1)
    # ==================================================
    def prediksi_ml(self):
        if model is None or scaler is None:
            messagebox.showerror("Error", "Model atau scaler belum dimuat.")
            return None

        try:
            # ⚠️ URUTAN HARUS SAMA DENGAN DATA TRAINING
            fitur = [
                "Glukosa",
                "Tekanan Darah",
                "Ketebalan Kulit",
                "Insulin",
                "BMI",
                "Riwayat Keluarga Diabetes",
                "Umur"
            ]

            input_values = []
            for f in fitur:
                val = self.data_input.get(f, "").strip()
                if val == "":
                    messagebox.showerror("Kesalahan ❌", f"Kolom '{f}' tidak boleh kosong.")
                    return None
                input_values.append(float(val))

            input_array = np.array([input_values])
            input_scaled = scaler.transform(input_array)

            return model.predict(input_scaled)[0]

        except Exception as e:
            messagebox.showerror("Error Prediksi", str(e))
            return None

    # ==================================================
    # RULE-BASED TIPE DIABETES
    # ==================================================
    def klasifikasi_tipe_diabetes(self):
        g = float(self.data_input["Glukosa"])
        td = float(self.data_input["Tekanan Darah"])
        kt = float(self.data_input["Ketebalan Kulit"])
        ins = float(self.data_input["Insulin"])
        bmi = float(self.data_input["BMI"])
        riwayat = float(self.data_input["Riwayat Keluarga Diabetes"])
        umur = int(float(self.data_input["Umur"]))

        # 🔴 TIPE 1
        if g > 180 and ins < 500 and umur > 30:
            return (
                "🔴 DIABETES TIPE 1 (PARAH)",
                "red",
                "▶ Suntik insulin seumur hidup\n"
                "▶ Kontrol gula darah rutin\n"
                "▶ Konsultasi dokter spesialis"
            )

        # 🟠 TIPE 2
        elif bmi >= 30 or td >= 140:
            return (
                "🟠 DIABETES TIPE 2 (SEDANG)",
                "orange",
                "▶ Olahraga rutin\n"
                "▶ Kontrol pola makan\n"
                "▶ Pemeriksaan berkala"
            )

        # 🟡 RINGAN
        elif g >= 140 or riwayat > 0.5:
            return (
                "🟡 DIABETES RINGAN",
                "#b59b00",
                "▶ Jaga pola makan\n"
                "▶ Edukasi gaya hidup sehat"
            )
    # ==================================================
    # EVALUASI AKHIR
    # ==================================================
    def evaluasi_diabetes(self):
        pred_ml = self.prediksi_ml()

        if pred_ml == 0:
            return (
                "🟢 TIDAK TERINDIKASI DIABETES",
                "green",
                "▶ Pertahankan pola hidup sehat\n"
                "▶ Konsumsi makanan bergizi\n"
                "▶ Rutin olahraga"
            )

        elif pred_ml == 1:
            return self.klasifikasi_tipe_diabetes()

        else:
            return (
                "⚠ DATA TIDAK VALID",
                "black",
                "▶ Periksa kembali input"
            )

    # ==================================================
    # GUI OUTPUT
    # ==================================================
    def tampilkan_jendela(self):
        hasil_window = tk.Toplevel(self.root)
        hasil_window.title("Hasil Prediksi Diabetes")
        hasil_window.state('zoomed')
        hasil_window.configure(bg=self.BG_COLOR)

        # JUDUL
        title_frame = tk.Frame(
            hasil_window,
            bg='white',
            highlightbackground=self.PRIMARY_COLOR,
            highlightthickness=3
        )
        title_frame.pack(fill='x', padx=40, pady=20)

        tk.Label(
            title_frame,
            text="📊 Hasil Prediksi Diabetes",
            font=self.title_font,
            bg='white',
            fg=self.PRIMARY_COLOR
        ).pack(pady=15)

                # =============================
        # INFO PASIEN
        # =============================
        nama = self.data_input.get("Nama Pasien", "-")
        umur = self.data_input.get("Umur", "-")

        info_box = tk.Text(
            hasil_window,
            bg=self.ENTRY_BG,
            font=self.content_font,
            height=4,
            padx=15,
            pady=10
        )
        info_box.pack(padx=40, pady=10, fill='x')

        info_box.insert(
            tk.END,
            f"Nama Pasien : {nama}\n"
            f"Umur        : {umur} tahun\n"
            "----------------------------------------"
        )

        info_box.tag_add("info", "1.0", "end")
        info_box.tag_config("info", font=('Arial', 12, 'bold'))
        info_box.config(state=tk.DISABLED)


        # HASIL
        hasil, warna, saran = self.evaluasi_diabetes()

        hasil_box = tk.Text(
            hasil_window,
            bg=self.ENTRY_BG,
            font=self.content_font,
            height=5,
            padx=15,
            pady=15
        )
        hasil_box.pack(padx=40, pady=10, fill='x')
        hasil_box.insert(tk.END, hasil)
        hasil_box.tag_add("hasil", "1.0", "end")
        hasil_box.tag_config("hasil", foreground=warna, font=('Arial', 14, 'bold'))
        hasil_box.config(state=tk.DISABLED)

        # SARAN
        saran_box = tk.Text(
            hasil_window,
            bg=self.ENTRY_BG,
            font=self.content_font,
            height=8,
            padx=15,
            pady=15
        )
        saran_box.pack(padx=40, pady=10, fill='x')
        saran_box.insert(tk.END, saran)
        saran_box.config(state=tk.DISABLED)


# ==================================================
# TESTING
# ==================================================
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Test Prediksi Diabetes")

    dummy_input = {
        "Glukosa": "220",
        "Tekanan Darah": "150",
        "Ketebalan Kulit": "15",
        "Insulin": "40",
        "BMI": "32",
        "Riwayat Keluarga Diabetes": "0.8",
        "Umur": "30",
    }

    tk.Button(
        root,
        text="Coba Prediksi",
        command=lambda: PredictionResult(root, dummy_input)
    ).pack(pady=40)

    root.mainloop()
