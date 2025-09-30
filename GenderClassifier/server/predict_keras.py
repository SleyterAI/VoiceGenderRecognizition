import librosa
import numpy as np
import tensorflow as tf

#Cargar modelo (.keras)
model = tf.keras.models.load_model("../model/gender_model.keras")

#Función de extracción (igual que en el entrenamiento)
def extract_features(file_path):
    audio, sr = librosa.load(file_path, sr=22050)
    mfccs = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
    mean = np.mean(mfccs.T, axis=0)
    std = np.std(mfccs.T, axis=0)
    return np.concatenate([mean, std])  

#Predicción
def predict_gender(audio_path):
    features = extract_features(audio_path)
    features = features.reshape(1, -1)  
    prediction = model.predict(features, verbose=0)
    label = np.argmax(prediction)
    return "male" if label == 0 else "female"

# Ejemplo de uso
#audio_path = r"C:\Users\Desktop\PryReconcVoz\GenderClassifier\training\dataset\male_wav\common_voice_es_42672182.wav"
#audio_path = r"C:\Users\Desktop\\audioPruebaWav.wav"
#print("Predicción obtenida...........:", predict_gender(audio_path))
