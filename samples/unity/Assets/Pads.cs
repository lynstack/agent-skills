using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.Controls;
using UnityEngine.InputSystem.Layouts;
using UnityEngine.InputSystem.LowLevel;

/// <summary>The samples about gamepads, and a way in for the checks.</summary>
public static class Pads
{
    public static Gamepad InUse => inUse;
    public static bool PlaysWithGamepad => playsWithGamepad;
    public static void Choose() => ChooseInput();
    public static void OnLost(System.Action act) => onLost = act;
    public static Gamepad Add(string system, string kind, string product, int vendor, int number) =>
        Announce(system, kind, product, vendor, number);
    public static Gamepad Add(string system, string kind, string product, int vendor, int number, string axes) =>
        Announce(system, kind, product, vendor, number, axes);
    public static void Push(Gamepad pad, GamepadButton button) => Press(pad, button);

//@ multi-platform-game/references/gamepads.md csharp
}
