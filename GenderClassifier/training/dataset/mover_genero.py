import pandas as pd
import shutil
import os
from tqdm import tqdm

# Rutas
ruta_base = r'C:\Users\astt2\Desktop\UTP\ciclo 9\JuegosInteractivos2\16\PryReconcVoz\DatasetVoices\cv-corpus-19.0-delta-2024-09-13\es'
ruta_tsv = os.path.join(ruta_base, 'other.tsv')
ruta_clips = os.path.join(ruta_base, 'clips')
ruta_destino_male = os.path.join(ruta_base, 'audio_male')
ruta_destino_female = os.path.join(ruta_base, 'audio_female')

# Crear carpetas destino si no existen
os.makedirs(ruta_destino_male, exist_ok=True)
os.makedirs(ruta_destino_female, exist_ok=True)

# Cargar archivo TSV
df = pd.read_csv(ruta_tsv, sep='\t')

# Normalizar valores
df['gender'] = df['gender'].str.lower().str.strip()

# Filtrar registros por género válido
df_filtrado = df[df['gender'].isin(['male_masculine', 'female_feminine'])]

# Contadores
movidos = 0
no_encontrados = 0

print(f"Moviendo archivos desde:\n{ruta_clips}\n")

# Recorrer registros
for _, row in tqdm(df_filtrado.iterrows(), total=len(df_filtrado)):
    archivo = row['path']
    genero = row['gender']

    origen = os.path.join(ruta_clips, archivo)
    destino = os.path.join(ruta_destino_male if genero == 'male_masculine' else ruta_destino_female, archivo)

    if os.path.exists(origen):
        shutil.move(origen, destino)
        movidos += 1
    else:
        no_encontrados += 1

# Resultados
print(f"\n Archivos movidos: {movidos}")
print(f" Archivos no encontrados: {no_encontrados}")



