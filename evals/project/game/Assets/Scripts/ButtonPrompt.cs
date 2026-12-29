using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.UI;

/// <summary>Shows which button of the gamepad jumps.</summary>
public class ButtonPrompt : MonoBehaviour
{
    [SerializeField] Text sign;

    void Update()
    {
        gameObject.SetActive(Gamepad.current != null);
        sign.text = "A";
    }
}
