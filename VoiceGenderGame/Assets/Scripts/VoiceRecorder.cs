using UnityEngine;
using System.Collections;
using System.IO;

public class VoiceRecorder : MonoBehaviour
{
    public AudioSource audioSource;
    private AudioClip recordedClip;
    private bool isRecording = false;
    public void StartRecording()
    {
        if (Microphone.devices.Length == 0)
        {
            Debug.LogError("No se detectó ningún micrófono.");
            return;
        }

        recordedClip = Microphone.Start(null, true, 300, 44100);
        isRecording = true;
        Debug.Log("🎙️ Grabación iniciada...");
    }

    public void StopRecordingAndSave()
    {
        if (!isRecording) return;

        int samplePosition = Microphone.GetPosition(null);
        Microphone.End(null);
        isRecording = false;

        // Recortar el clip según el tiempo real grabado
        float[] samples = new float[recordedClip.samples * recordedClip.channels];
        recordedClip.GetData(samples, 0);

        float[] trimmedSamples = new float[samplePosition * recordedClip.channels];
        System.Array.Copy(samples, trimmedSamples, trimmedSamples.Length);

        AudioClip trimmedClip = AudioClip.Create("TrimmedClip", samplePosition, recordedClip.channels, recordedClip.frequency, false);
        trimmedClip.SetData(trimmedSamples, 0);

        SaveWav("recorded_audio.wav", trimmedClip);
        Debug.Log("✅ Grabación finalizada y guardada.");
    }

    private void SaveWav(string filename, AudioClip clip)
    {
        var filepath = Path.Combine(Application.persistentDataPath, filename);
        Debug.Log("Guardando WAV en: " + filepath);
        SavWav.Save(filepath, clip);
    }
}

