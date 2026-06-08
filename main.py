import tkinter as tk
from input_data_gui import InputForm
from hasil_prediksi_gui import PredictionResult


def run_prediction_and_display_result(data):
    """
    Fungsi callback dari InputForm
    Dipanggil saat tombol 'Kirim Data' ditekan
    """
    PredictionResult(root, data)


# =========================
# MAIN PROGRAM
# =========================
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Aplikasi Prediksi Diabetes")

    # Full screen
    root.state('zoomed')
    root.resizable(False, False)
    root.configure(bg='#e3d9f1')

    # Input Form
    input_form = InputForm(root, run_prediction_and_display_result)
    input_form.pack(fill='both', expand=True, padx=40, pady=0)

    root.mainloop()
