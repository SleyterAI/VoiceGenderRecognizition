using System.Collections;
using System.IO;
using UnityEngine;
using UnityEngine.Networking;

public class VoiceSender : MonoBehaviour
{
    public string serverUrl = "http://localhost:5000/analyze";
    public string recordedFileName = "recorded_audio.wav";
    public AudioSource audioSource;

    public void SendAndPlay()
    {
        StartCoroutine(SendAudioAndPlayResponse());
    }

    IEnumerator SendAudioAndPlayResponse()
    {
        string path = Path.Combine(Application.persistentDataPath, recordedFileName);
        if (!File.Exists(path))
        {
            Debug.LogError("Archivo de audio no encontrado: " + path);
            yield break;
        }

        byte[] audioData = File.ReadAllBytes(path);
        WWWForm form = new WWWForm();
        form.AddBinaryData("file", audioData, recordedFileName, "audio/wav");

        UnityWebRequest www = UnityWebRequest.Post(serverUrl, form);
        yield return www.SendWebRequest();

        if (www.result == UnityWebRequest.Result.Success)
        {
            Debug.Log("Respuesta recibida desde el servidor");

            // Guardar el archivo de respuesta
            string responsePath = Path.Combine(Application.persistentDataPath, "response.wav");
            File.WriteAllBytes(responsePath, www.downloadHandler.data);

            // Reproducir audio
            yield return StartCoroutine(PlayAudioFromPath(responsePath));


        }
        else
        {
            Debug.LogError("Error al enviar audio: " + www.error);
        }
    }

    IEnumerator PlayAudioFromPath(string filePath)
    {
        using (UnityWebRequest www = UnityWebRequestMultimedia.GetAudioClip("file://" + filePath, AudioType.WAV))
        {
            yield return www.SendWebRequest();

            if (www.result == UnityWebRequest.Result.Success)
            {
                AudioClip clip = DownloadHandlerAudioClip.GetContent(www);
                audioSource.clip = clip;
                audioSource.Play();
            }
            else
            {
                Debug.LogError("Error al reproducir audio: " + www.error);
                yield break;
            }
        }
    }

    public void StopAndSend()
    {
        GetComponent<VoiceRecorder>().StopRecordingAndSave();
        GetComponent<VoiceSender>().SendAndPlay();
    }


}
