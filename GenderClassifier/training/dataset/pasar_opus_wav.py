import os
import ffmpeg
import tkinter as tk
from tkinter import filedialog

def convertir_opus_a_wav(carpeta_entrada, carpeta_salida):
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)

    for archivo in os.listdir(carpeta_entrada):
        if archivo.lower().endswith('.opus'):
            ruta_opus = os.path.join(carpeta_entrada, archivo)
            nombre_sin_ext = os.path.splitext(archivo)[0]
            ruta_wav = os.path.join(carpeta_salida, nombre_sin_ext + '.wav')

            print(f"🔄 Convirtiendo: {archivo} → {nombre_sin_ext}.wav")
            try:
                (
                    ffmpeg
                    .input(ruta_opus)
                    .output(ruta_wav, format='wav')
                    .run(quiet=True, overwrite_output=True)
                )
                print(f"✅ Guardado: {ruta_wav}")
            except ffmpeg.Error as e:
                print(f"❌ Error al convertir {archivo}: {e}")

# --- Ventanas para seleccionar carpetas ---
root = tk.Tk()
root.withdraw()

print("📁 Selecciona la carpeta que contiene archivos .opus:")
carpeta_entrada = filedialog.askdirectory(title="Seleccionar carpeta de entrada (.opus)")

print("📁 Selecciona la carpeta donde se guardarán los .wav:")
carpeta_salida = filedialog.askdirectory(title="Seleccionar carpeta de salida (.wav)")

# --- Ejecutar conversión ---
if carpeta_entrada and carpeta_salida:
    convertir_opus_a_wav(carpeta_entrada, carpeta_salida)
else:
    print("⚠️ No se seleccionaron ambas carpetas.")
