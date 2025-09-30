from pydub import AudioSegment
import os

# Rutas de entrada
ruta_male_mp3 = r'C:\Users\astt2\Desktop\UTP\ciclo 9\JuegosInteractivos2\16\PryReconcVoz\GenderClassifier\training\dataset\male'
ruta_female_mp3 = r'C:\Users\astt2\Desktop\UTP\ciclo 9\JuegosInteractivos2\16\PryReconcVoz\GenderClassifier\training\dataset\female'

# Rutas de salida
ruta_male_wav = r'C:\Users\astt2\Desktop\UTP\ciclo 9\JuegosInteractivos2\16\PryReconcVoz\GenderClassifier\training\dataset\male_wav'
ruta_female_wav = r'C:\Users\astt2\Desktop\UTP\ciclo 9\JuegosInteractivos2\16\PryReconcVoz\GenderClassifier\training\dataset\female_wav'

# Asegúrate de que las carpetas de salida existan
os.makedirs(ruta_male_wav, exist_ok=True)
os.makedirs(ruta_female_wav, exist_ok=True)

# Función para convertir archivos .mp3 a .wav
def convertir_mp3_a_wav(ruta_entrada, ruta_salida):
    for archivo in os.listdir(ruta_entrada):
        if archivo.endswith('.mp3'):
            ruta_completa = os.path.join(ruta_entrada, archivo)
            audio = AudioSegment.from_mp3(ruta_completa)
            nombre_sin_ext = os.path.splitext(archivo)[0]
            ruta_salida_wav = os.path.join(ruta_salida, f'{nombre_sin_ext}.wav')
            audio.export(ruta_salida_wav, format='wav')
            print(f'Convertido: {archivo} → {ruta_salida_wav}')

# Convertir los archivos
print("Convirtiendo archivos de voz masculina...")
convertir_mp3_a_wav(ruta_male_mp3, ruta_male_wav)

print("\nConvirtiendo archivos de voz femenina...")
convertir_mp3_a_wav(ruta_female_mp3, ruta_female_wav)

print("\n✅ Conversión completa.")

