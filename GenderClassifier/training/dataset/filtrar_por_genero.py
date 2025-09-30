import pandas as pd
import os
import shutil

# Ruta base del dataset
base_dir = r"C:\Users\astt2\Desktop\UTP\ciclo 9\JuegosInteractivos2\16\PryReconcVoz\DatasetVoices\cv-corpus-21.0-delta-2025-03-14-es\cv-corpus-21.0-delta-2025-03-14\es"
clips_dir = os.path.join(base_dir, "clips")
tsv_path = os.path.join(base_dir, "validated.tsv")

# Leer el archivo TSV
df = pd.read_csv(tsv_path, sep='\t')

# Filtrar por género
df_male = df[df["gender"] == "male"]
df_female = df[df["gender"] == "female"]

print(f"Audios masculinos: {len(df_male)}")
print(f"Audios femeninos: {len(df_female)}")

# Crear carpetas destino
male_folder = os.path.join(base_dir, "clips_male")
female_folder = os.path.join(base_dir, "clips_female")
os.makedirs(male_folder, exist_ok=True)
os.makedirs(female_folder, exist_ok=True)

# Copiar archivos
for fname in df_male["path"]:
    src = os.path.join(clips_dir, fname)
    dst = os.path.join(male_folder, fname)
    if os.path.exists(src):
        shutil.copy(src, dst)

for fname in df_female["path"]:
    src = os.path.join(clips_dir, fname)
    dst = os.path.join(female_folder, fname)
    if os.path.exists(src):
        shutil.copy(src, dst)

print("✅ Copia completada.")
