using UnityEngine;
using UnityEngine.InputSystem;

/// <summary>Left half of the screen moves, right half jumps.</summary>
public class TouchControls : MonoBehaviour
{
    [SerializeField] Player player;

    void Update()
    {
        if (Touchscreen.current == null)
            return;
        var touch = Touchscreen.current.primaryTouch;
        var at = touch.position.ReadValue();
        if (touch.press.isPressed && at.x < Screen.width / 2)
            player.Move(Mathf.Sign(at.x - Screen.width / 4));
        else if (touch.press.wasPressedThisFrame)
            player.Jump();
    }
}
