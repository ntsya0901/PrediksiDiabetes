
import tkinter as tk
from input_data_gui import InputForm
from hasil_prediksi_gui import PredictionResult

def run_prediction_and_display_result(data):
    """Fungsi yang dipanggil dari InputForm saat tombol Kirim ditekan."""
    
    # 1. (Di sini Anda akan menempatkan logika ML nyata, misalnya memuat model)
    # prediction_result = run_ml_model(data)
    
    # 2. Tampilkan jendela hasil
    PredictionResult(root, data)


# --- Setup Jendela Utama ---
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Aplikasi Prediksi Diabetes")
    
    # Layar Penuh/Maksimum
    root.state('zoomed') 
    root.resizable(False, False)
    root.configure(bg='#e3d9f1')

    # Buat instance InputForm dan berikan fungsi callback 'run_prediction_and_display_result'
    # 'root' adalah master/parent untuk form ini
    input_form = InputForm(root, run_prediction_and_display_result)
    input_form.pack(fill='both', expand=True, padx=40, pady=0) 

    root.mainloop()