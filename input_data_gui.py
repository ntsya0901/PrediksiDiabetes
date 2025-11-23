# input_gui.py - Versi dengan Tampilan yang Lebih Menarik

import tkinter as tk
from tkinter import filedialog, messagebox, font

class InputForm(tk.Frame):
    """
    Form input data menggunakan tkinter dengan tampilan yang lebih menarik.
    """
    def __init__(self, master, kirim_callback):
        # Palet Warna
        self.PRIMARY_COLOR = '#6a0dad'  # Ungu gelap sebagai warna utama
        self.ACCENT_COLOR = '#ff6b6b'   # Merah muda/salmon untuk aksen (misalnya pada tombol)
        self.BG_COLOR = '#f4f4f9'       # Abu-abu muda untuk latar belakang utama
        self.ENTRY_BG = '#ffffff'       # Putih untuk latar belakang input
        self.TEXT_COLOR = '#333333'     # Abu-abu gelap untuk teks
        
        super().__init__(master, bg=self.BG_COLOR, padx=40, pady=30)
        self.master = master
        self.kirim_callback = kirim_callback 
        self.entry_fields = {}
        
        # Pengaturan Font
        try:
            self.title_font = font.Font(family="Arial", size=24, weight="bold")
            self.button_font = font.Font(family="Arial", size=14, weight="bold")
            self.label_font = font.Font(family="Arial", size=12, weight="normal")
        except Exception:
            self.title_font = font.Font(family="Helvetica", size=24, weight="bold")
            self.button_font = font.Font(family="Helvetica", size=14, weight="bold")
            self.label_font = font.Font(family="Arial", size=12, weight="normal")

        self.create_widgets()
        
    def _on_enter(self, event):
        """Efek hover saat kursor masuk ke tombol."""
        event.widget['bg'] = '#e8d4ff'  # Warna lebih terang

    def _on_leave(self, event):
        """Efek hover saat kursor keluar dari tombol."""
        event.widget['bg'] = 'white'

    def input_file_csv(self):
        """Fungsi untuk menangani klik tombol 'Input File CSV'."""
        filepath = filedialog.askopenfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        if filepath:
            # Gunakan warna aksen di messagebox
            messagebox.showinfo("File Dipilih 🎉", f"File CSV berhasil dipilih:\n{filepath}\nSiap untuk diolah.")
            # Di sini Anda bisa menyimpan filepath ke sebuah variabel kelas jika diperlukan
        else:
            messagebox.showwarning("Peringatan ⚠️", "Pemilihan file CSV dibatalkan.")
    
    def kirim_data(self):
        """Mengambil data dari input dan memanggil callback."""
        data = {label_name: field.get() for label_name, field in self.entry_fields.items()}

        if not data.get('Nama Pasien') or not data.get('Glukosa Plasma'):
            messagebox.showerror("Kesalahan ❌", "Nama Pasien dan Glukosa Plasma harus diisi sebelum mengirim.")
            return

        self.kirim_callback(data)
        messagebox.showinfo("Data Terkirim ✅", "Data telah berhasil dikirim untuk diproses.")

    def create_widgets(self):
        # 1. Judul Halaman
        title_frame = tk.Frame(self, bg='white', relief=tk.FLAT, bd=0)
        title_frame.pack(pady=(10, 20), padx=0, fill='x')
        title_frame.config(highlightbackground=self.PRIMARY_COLOR, highlightthickness=3) 

        title_label = tk.Label(
            title_frame, 
            text="🏥 Input Data Pemeriksaan Pasien", 
            font=self.title_font, 
            bg='white', 
            fg=self.PRIMARY_COLOR, 
            pady=15
        )
        title_label.pack(fill='x')

        # 2. Area Input (Grid)
        input_grid = tk.Frame(self, bg=self.BG_COLOR, padx=10, pady=10)
        input_grid.pack(padx=10, pady=10, fill='x', expand=True)

        labels = [
            "Nama Pasien", "Usia", "Glukosa Plasma", "Tekanan Darah Diastolik", 
            "Ketebalan Kulit", "Kadar Insulin", "Indeks Massa Tubuh", 
            "Riwayat Keluarga Diabetes"
        ]

        for i, text in enumerate(labels):
            # Label
            lbl = tk.Label(
                input_grid, 
                text=text, 
                font=self.label_font, 
                bg=self.BG_COLOR, 
                fg=self.TEXT_COLOR,
                justify=tk.LEFT, 
                anchor='w'
            )
            lbl.grid(row=i, column=0, sticky='w', padx=5, pady=8)
            
            # Separator
            separator = tk.Label(input_grid, text=":", font=self.label_font, bg=self.BG_COLOR, fg=self.TEXT_COLOR, width=2)
            separator.grid(row=i, column=1, sticky='w', padx=2)
            
            # Entry Field
            entry = tk.Entry(
                input_grid, 
                width=50, 
                bg=self.ENTRY_BG, 
                bd=1, 
                relief=tk.SOLID,  # Menggunakan relief SOLID untuk tampilan box
                highlightthickness=0, 
                insertwidth=1,
                font=('Arial', 12),
                fg=self.TEXT_COLOR
            )
            entry.grid(row=i, column=2, sticky='ew', padx=10, pady=8, ipady=5)
            self.entry_fields[text] = entry

        input_grid.grid_columnconfigure(2, weight=1)

        # 3. Area Tombol
        button_frame = tk.Frame(self, bg=self.BG_COLOR)
        button_frame.pack(pady=(20, 10), padx=10, fill='x')

        # Tombol CSV
        btn_csv = tk.Button(
            button_frame, text="📥 Input File CSV", command=self.input_file_csv, 
            font=self.button_font, bg='white', fg=self.PRIMARY_COLOR, 
            padx=25, pady=12, bd=0, relief=tk.FLAT, 
            activebackground=self.PRIMARY_COLOR, activeforeground='white', cursor='hand2'
        )
        btn_csv.pack(side=tk.LEFT, padx=(0, 10))
        btn_csv.bind("<Enter>", self._on_enter)
        btn_csv.bind("<Leave>", self._on_leave)

        # Tombol Kirim
        btn_kirim = tk.Button(
            button_frame, text="Kirim Data 🚀", command=self.kirim_data, 
            font=self.button_font, bg=self.ACCENT_COLOR, fg='white', 
            padx=35, pady=12, bd=0, relief=tk.FLAT, 
            activebackground=self.PRIMARY_COLOR, activeforeground='white', cursor='hand2'
        )
        # Menambahkan efek hover khusus untuk tombol utama
        btn_kirim.bind("<Enter>", lambda e: e.widget.config(bg=self.PRIMARY_COLOR))
        btn_kirim.bind("<Leave>", lambda e: e.widget.config(bg=self.ACCENT_COLOR))
        btn_kirim.pack(side=tk.RIGHT)

# --- Contoh Penggunaan ---
# (Pastikan Anda memiliki fungsi 'handle_kirim' yang menangani data yang dikirim)
def handle_kirim(data):
    print("Data yang Diterima:")
    for key, value in data.items():
        print(f"- {key}: {value}")

if __name__ == '__main__':
    root = tk.Tk()
    root.title("Aplikasi Pemeriksaan Kesehatan")
    root.geometry("800x650") # Ukuran jendela yang lebih ideal
    root.resizable(False, False) # Membuat jendela tidak bisa diubah ukurannya untuk menjaga tata letak

    app = InputForm(root, handle_kirim)
    app.pack(fill='both', expand=True)

    root.mainloop()