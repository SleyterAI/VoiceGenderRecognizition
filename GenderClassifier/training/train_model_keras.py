import os
import numpy as np
import librosa
from sklearn.model_selection import train_test_split
from collections import Counter
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Input
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping

#Configuración
DATASET_PATH = r"C:\Users\astt2\Desktop\UTP\ciclo 9\JuegosInteractivos2\16\PryReconcVoz\GenderClassifier\training\dataset"
GENDER_LABELS = {'male_wav': 0, 'female_wav': 1}

#Función para extraer características
def extract_features(file_path):
    audio, sr = librosa.load(file_path, sr=22050)
    mfccs = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
    mean = np.mean(mfccs.T, axis=0)
    std = np.std(mfccs.T, axis=0)
    return np.concatenate([mean, std])  

#Cargar dataset
X, y = [], []

for gender_folder in GENDER_LABELS:
    folder_path = os.path.join(DATASET_PATH, gender_folder)
    for filename in os.listdir(folder_path):
        if filename.endswith(".wav"):
            file_path = os.path.join(folder_path, filename)
            features = extract_features(file_path)
            X.append(features)
            y.append(GENDER_LABELS[gender_folder])

X = np.array(X)
y = np.array(y)

#Verificar balance de clases
print("Distribución de clases:", Counter(y))

#Codificación one-hot
y_cat = to_categorical(y, num_classes=2)

#División de datos estratificada
X_train, X_test, y_train, y_test = train_test_split(
    X, y_cat, test_size=0.2, stratify=y, random_state=42
)

#Crear modelo
model = Sequential([
    Input(shape=(26,)),
    Dense(128, activation='relu'),
    Dropout(0.3),
    Dense(64, activation='relu'),
    Dense(2, activation='softmax')
])

model.compile(loss='categorical_crossentropy', optimizer=Adam(), metrics=['accuracy'])

# Early stopping
early_stop = EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)

#Entrenar modelo
model.fit(
    X_train, y_train,
    epochs=50,
    batch_size=8,
    validation_data=(X_test, y_test),
    callbacks=[early_stop]
)

#Guardar modelo keras
output_path = r"C:\Users\astt2\Desktop\UTP\ciclo 9\JuegosInteractivos2\16\PryReconcVoz\GenderClassifier\model\gender_model.keras"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
model.save(output_path)

print(f" Modelo guardado correctamente en: {output_path}")
