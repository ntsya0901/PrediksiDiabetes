import tkinter as tk
from tkinter import font

class PredictionResult:
    """
    Kelas untuk menampilkan hasil prediksi dalam jendela Toplevel yang diperbarui
    dengan tampilan visual yang lebih menarik dan konsisten.
    """
    def __init__(self, root, data_input):
        self.root = root
        self.data_input = data_input
        
        # Palet Warna dan Font (SENADA dengan InputForm)
        self.PRIMARY_COLOR = '#6a0dad'  # Ungu gelap
        self.ACCENT_COLOR = '#ff6b6b'   # Merah muda/salmon
        self.BG_COLOR = '#f4f4f9'       # Abu-abu muda untuk latar belakang utama
        self.ENTRY_BG = '#ffffff'       # Putih untuk latar belakang hasil/saran
        self.TEXT_COLOR = '#333333'     # Abu-abu gelap untuk teks
        
        try:
            self.title_font = font.Font(family="Arial", size=24, weight="bold")
            self.label_font = font.Font(family="Arial", size=14, weight="bold")
            self.content_font = font.Font(family="Arial", size=12, weight="normal")
        except Exception:
            self.title_font = font.Font(family="Helvetica", size=24, weight="bold")
            self.label_font = font.Font(family="Helvetica", size=14, weight="bold")
            self.content_font = font.Font(family="Arial", size=12, weight="normal")

        self.tampilkan_jendela()

    def tampilkan_jendela(self):
        """Membuat dan menampilkan jendela Hasil Prediksi dengan tata letak yang diperbarui."""
        
        hasil_window = tk.Toplevel(self.root)
        hasil_window.title("Hasil Prediksi Pasien")
        
        # Jendela Maksimum
        hasil_window.state('zoomed')
        
        hasil_window.configure(bg=self.BG_COLOR)
        
        # Konfigurasi weight agar frame di dalamnya melebar/tinggi
        hasil_window.grid_columnconfigure(0, weight=1)
        hasil_window.grid_rowconfigure(0, weight=0)  # Row Judul tidak melebar vertikal
        hasil_window.grid_rowconfigure(1, weight=1)  # Row Konten melebar vertikal
        
        # 1. --- Area Judul (Frame) ---
        title_frame = tk.Frame(hasil_window, bg='white', relief=tk.FLAT, bd=0)
        title_frame.grid(row=0, column=0, pady=(30, 15), padx=40, sticky='ew') 
        # Menggunakan highlight konsisten
        title_frame.config(highlightbackground=self.PRIMARY_COLOR, highlightthickness=3) 

        title_label = tk.Label(
            title_frame, text="✅ Hasil Prediksi Risiko Diabetes", 
            font=self.title_font, bg='white', fg=self.PRIMARY_COLOR, pady=15
        )
        title_label.pack(fill='x')

        # 2. --- Area Konten Hasil ---
        content_frame = tk.Frame(hasil_window, bg=self.BG_COLOR, padx=30, pady=20)
        content_frame.grid(row=1, column=0, padx=40, pady=(0, 40), sticky='nsew') 
        
        # Atur bobot kolom dan baris agar area teks mengisi frame
        content_frame.grid_columnconfigure(1, weight=1) 
        content_frame.grid_rowconfigure(0, weight=1) # Hasil
        content_frame.grid_rowconfigure(1, weight=1) # Saran

        # --- Bagian Hasil Pemeriksaan (Row 0) ---
        lbl_hasil = tk.Label(
            content_frame, 
            text="HASIL PREDIKSI:", 
            font=self.label_font, 
            bg=self.BG_COLOR, 
            fg=self.TEXT_COLOR,
            anchor='nw'
        )
        lbl_hasil.grid(row=0, column=0, sticky='nw', pady=10, padx=5) 

        # Menggunakan frame untuk membungkus Text area agar terlihat lebih rapi
        hasil_text_frame = tk.Frame(content_frame, bg=self.ENTRY_BG, bd=1, relief=tk.SOLID)
        hasil_text_frame.grid(row=0, column=1, sticky='nsew', padx=10, pady=10)
        
        txt_hasil = tk.Text(
            hasil_text_frame, height=5, width=30, 
            bg=self.ENTRY_BG, bd=0, padx=15, pady=15, 
            font=self.content_font, fg=self.TEXT_COLOR, wrap=tk.WORD
        )
        txt_hasil.pack(fill='both', expand=True) # Text mengisi frame pembungkus
        
        # Logika SIMULASI Hasil Prediksi
        glukosa = self.data_input.get('Glukosa Plasma', '0')
        nama_pasien = self.data_input.get('Nama Pasien', 'N/A')
        
        try:
            glukosa_val = float(glukosa)
            if glukosa_val >= 140:
                hasil_simulasi = "🔴 Pasien SIMULASI terindikasi **Positif** Diabetes. (Glukosa $\\ge 140$ mg/dL)"
                hasil_color = 'red'
            elif glukosa_val < 70:
                hasil_simulasi = "⚠️ Pasien SIMULASI mengalami Hipoglikemia. (Glukosa $< 70$ mg/dL)"
                hasil_color = 'orange'
            else:
                hasil_simulasi = "🟢 Pasien SIMULASI terindikasi **Negatif** Diabetes. (Glukosa $70 - 139$ mg/dL)"
                hasil_color = 'green'
        except ValueError:
            hasil_simulasi = "Data Glukosa tidak valid. Harap periksa input."
            hasil_color = self.TEXT_COLOR

        output_text = (
            f"Nama Pasien: {nama_pasien}\n"
            f"Glukosa Plasma: {glukosa} mg/dL\n\n"
            f"{hasil_simulasi}"
        )
        
        txt_hasil.insert(tk.END, output_text)
        txt_hasil.tag_add("hasil_tag", "4.0", "end") # Tag mulai dari baris 4
        txt_hasil.tag_config("hasil_tag", foreground=hasil_color, font=('Arial', 14, 'bold'))
        txt_hasil.config(state=tk.DISABLED)

        # --- Bagian Saran (Row 1) ---
        lbl_saran = tk.Label(
            content_frame, 
            text="SARAN & REKOMENDASI:", 
            font=self.label_font, 
            bg=self.BG_COLOR, 
            fg=self.TEXT_COLOR,
            anchor='nw'
        )
        lbl_saran.grid(row=1, column=0, sticky='nw', pady=10, padx=5)

        # Menggunakan frame untuk membungkus Text area agar terlihat lebih rapi
        saran_text_frame = tk.Frame(content_frame, bg=self.ENTRY_BG, bd=1, relief=tk.SOLID)
        saran_text_frame.grid(row=1, column=1, sticky='nsew', padx=10, pady=10)
        
        txt_saran = tk.Text(
            saran_text_frame, height=5, width=30, 
            bg=self.ENTRY_BG, bd=0, padx=15, pady=15, 
            font=self.content_font, fg=self.TEXT_COLOR, wrap=tk.WORD
        )
        txt_saran.pack(fill='both', expand=True) # Text mengisi frame pembungkus
        
        saran_simulasi = (
            "▶️ Lakukan pemeriksaan lebih lanjut (misalnya: Tes Toleransi Glukosa Oral) "
            "dan konsultasikan segera dengan dokter spesialis.\n\n"
            "▶️ Mulai terapkan gaya hidup sehat secara konsisten: perhatikan diet rendah gula dan karbohidrat olahan, "
            "serta lakukan olahraga teratur minimal 30 menit per hari.\n\n"
            "▶️ Bagi pasien dengan riwayat keluarga diabetes, pantauan rutin sangat disarankan."
        )
        txt_saran.insert(tk.END, saran_simulasi)
        txt_saran.config(state=tk.DISABLED)

        # Modalitas
        hasil_window.transient(self.root)
        hasil_window.grab_set()
        # Menunggu sampai jendela ini ditutup
        self.root.wait_window(hasil_window)

# --- Contoh Penggunaan/Testing ---
if __name__ == '__main__':
    def dummy_kirim(data):
        print("Data diterima di root:", data)

    root = tk.Tk()
    root.title("Aplikasi Utama")
    # Contoh Data Input (simulasi dari InputForm)
    data_test = {
        "Nama Pasien": "Budi Santoso", 
        "Usia": "45", 
        "Glukosa Plasma": "165", 
        "Tekanan Darah Diastolik": "80", 
        "Ketebalan Kulit": "35", 
        "Kadar Insulin": "120", 
        "Indeks Massa Tubuh": "33.6", 
        "Riwayat Keluarga Diabetes": "0.627"
    }

    # Frame dummy untuk meniru InputForm agar jendela Toplevel bisa muncul
    main_frame = tk.Frame(root, bg='#f4f4f9', padx=40, pady=30)
    main_frame.pack(fill='both', expand=True)

    tk.Label(main_frame, text="Jendela Utama", font=('Arial', 18)).pack(pady=50)

    # Tombol untuk memicu hasil prediksi
    def show_prediction():
        PredictionResult(root, data_test)

    tk.Button(main_frame, text="Tampilkan Hasil Prediksi", command=show_prediction, 
            bg='#ff6b6b', fg='white', font=('Arial', 14, 'bold'), padx=20, pady=10).pack()

    root.mainloop()