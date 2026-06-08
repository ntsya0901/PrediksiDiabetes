import tkinter as tk
from tkinter import filedialog, messagebox, font


class InputForm(tk.Frame):
    def __init__(self, master, kirim_callback):
        super().__init__(master, bg='#f4f4f9', padx=40, pady=30)

        self.PRIMARY_COLOR = '#6a0dad'
        self.ACCENT_COLOR = '#ff6b6b'
        self.BG_COLOR = '#f4f4f9'
        self.ENTRY_BG = '#ffffff'
        self.TEXT_COLOR = '#333333'

        self.master = master
        self.kirim_callback = kirim_callback
        self.entry_fields = {}

        # FONT
        self.title_font = font.Font(family="Arial", size=24, weight="bold")
        self.button_font = font.Font(family="Arial", size=14, weight="bold")
        self.label_font = font.Font(family="Arial", size=12)

        self.create_widgets()

    def _on_enter(self, event):
        event.widget['bg'] = '#e8d4ff'

    def _on_leave(self, event):
        event.widget['bg'] = 'white'

    def kirim_data(self):
        data = {k: v.get() for k, v in self.entry_fields.items()}

        if not data.get("Nama Pasien") or not data.get("Glukosa"):
            messagebox.showerror("Kesalahan ❌", "Nama Pasien dan Glukosa wajib diisi.")
            return

        self.kirim_callback(data)
        messagebox.showinfo("Sukses ✅", "Data berhasil dikirim.")

    def create_widgets(self):
        title_frame = tk.Frame(self, bg='white', highlightbackground=self.PRIMARY_COLOR, highlightthickness=3)
        title_frame.pack(fill='x', pady=20)

        tk.Label(
            title_frame,
            text="🏥 Input Data Pemeriksaan Pasien",
            font=self.title_font,
            bg='white',
            fg=self.PRIMARY_COLOR
        ).pack(pady=15)

        input_grid = tk.Frame(self, bg=self.BG_COLOR)
        input_grid.pack(fill='x')

        labels = [
            "Nama Pasien",
            "Glukosa",
            "Tekanan Darah",
            "Ketebalan Kulit",
            "Insulin",
            "BMI",
            "Riwayat Keluarga Diabetes",
            "Umur"
        ]

        for i, text in enumerate(labels):
            tk.Label(
                input_grid,
                text=text,
                font=self.label_font,
                bg=self.BG_COLOR,
                fg=self.TEXT_COLOR
            ).grid(row=i, column=0, sticky='w', pady=8)

            tk.Label(input_grid, text=":", bg=self.BG_COLOR).grid(row=i, column=1)

            entry = tk.Entry(
                input_grid,
                width=40,
                bg=self.ENTRY_BG,
                font=('Arial', 12)
            )
            entry.grid(row=i, column=2, padx=10, pady=8)
            self.entry_fields[text] = entry

        button_frame = tk.Frame(self, bg=self.BG_COLOR)
        button_frame.pack(fill='x', pady=20)

        btn_kirim = tk.Button(
            button_frame,
            text="Kirim Data 🚀",
            command=self.kirim_data,
            font=self.button_font,
            bg=self.ACCENT_COLOR,
            fg='white'
        )
        btn_kirim.pack(side=tk.RIGHT)


def handle_kirim(data):
    from hasil_prediksi_gui import PredictionResult
    PredictionResult(tk.Tk(), data)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Aplikasi Pemeriksaan Kesehatan")
    root.geometry("800x650")

    app = InputForm(root, handle_kirim)
    app.pack(fill='both', expand=True)

    root.mainloop()
