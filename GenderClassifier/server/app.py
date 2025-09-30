import os
import whisper
import asyncio
import edge_tts
from pydub import AudioSegment
from werkzeug.utils import secure_filename
from flask import Flask, request, send_file, jsonify

from predict_keras import predict_gender #predict_keras.py

app = Flask(__name__)
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "../temp")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

AUDIO_INPUT_PATH = os.path.join(UPLOAD_FOLDER, "audio_input.wav")
RESPONSE_OUTPUT_PATH = os.path.join(UPLOAD_FOLDER, "response.wav")

# Cargar modelo Whisper
whisper_model = whisper.load_model("base")

#transcribir audio -> texto
def transcribe_audio(filepath):
    result = whisper_model.transcribe(filepath, language="es")
    return result["text"]

#sintetizar texto -> audio generado
def synthesize_voice(text, gender, output_path):
    voice = "es-MX-JorgeNeural" if gender == "male" else "es-MX-DaliaNeural"
    
    temp_mp3 = os.path.join(UPLOAD_FOLDER, "temp_edge.mp3")  # CAMBIADO A MP3

    async def synthesize():
        communicate = edge_tts.Communicate(text=text, voice=voice)
        await communicate.save(temp_mp3)  # GUARDAR COMO MP3

    asyncio.run(synthesize())

    # Convertir MP3 a WAV 
    audio = AudioSegment.from_file(temp_mp3, format="mp3")
    audio.export(output_path, format="wav", codec="pcm_s16le")
    
    if os.path.exists(temp_mp3):
        os.remove(temp_mp3)

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    filename = secure_filename(file.filename)
    file.save(AUDIO_INPUT_PATH)

    try:
        # 1. Detectar género
        gender = predict_gender(AUDIO_INPUT_PATH)
        print("🎯Género detectado:", gender)
        

        # 2. Transcribir texto
        text = transcribe_audio(AUDIO_INPUT_PATH)
        print("--> Texto detectado:", text)
        
    
        # 3. Generar voz con mismo género
        synthesize_voice(text, gender, RESPONSE_OUTPUT_PATH)

        # 4. Enviar archivo generado a Unity
        return send_file(RESPONSE_OUTPUT_PATH, mimetype="audio/wav")

        #descomentar en pruebas postman
        #return jsonify({
           # 'gender': gender,
           # 'transcription': text    
        #})
    except Exception as e:
        print("Error:", str(e))
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)

