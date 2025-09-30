using UnityEngine;
using UnityEngine.UI;

public class AudioController : MonoBehaviour
{
    public Button btnGrabar;
    public Button btnEnviar;

    void Update()
    {
        // Tecla G para grabar
        if (Input.GetKeyDown(KeyCode.G))
        {
            Debug.Log("Grabando (tecla G presionada)");
            btnGrabar.onClick.Invoke();
        }

        // Tecla S para enviar
        if (Input.GetKeyDown(KeyCode.F))
        {
            Debug.Log("Enviando (tecla F presionada)");
            btnEnviar.onClick.Invoke();
        }
    }
}

