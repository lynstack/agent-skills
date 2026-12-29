#if UNITY_EDITOR
using System;
using System.Collections;
using UnityEditor;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;

/// <summary>Plays the samples with virtual devices. Each line in the log starts with SAMPLES and says OK or WRONG.</summary>
public class Checks : MonoBehaviour
{
    const int DpadUp = 19, ButtonL2 = 104, ButtonR2 = 105;   // Android's numbers of keys

    [RuntimeInitializeOnLoadMethod]
    static void Begin() => new GameObject("checks").AddComponent<Checks>();

    public static void Is(string what, bool isRight) => Debug.Log($"SAMPLES {(isRight ? "OK" : "WRONG")} {what}");

    IEnumerator Start()
    {
        InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
        InputSystem.settings.editorInputBehaviorInPlayMode =
            InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
        Application.runInBackground = true;
        Application.logMessageReceived += (text, stack, kind) =>
        {
            // the editor has errors of its own, such as from its search
            if (kind == LogType.Exception && stack.Contains("Assets/"))
                Is(text, false);
        };
        yield return null;
        yield return CheckLayouts();
        yield return CheckNintendoOnAndroid();
        yield return CheckInputInUse();
        yield return CheckBackButton();
        Debug.Log("SAMPLES DONE");
        EditorApplication.Exit(0);
    }

    /// <summary>What Unity takes a gamepad for, by the words of each system.</summary>
    static IEnumerator CheckLayouts()
    {
        var pads = new (string system, string product, int vendor, int number, string layout)[]
        {
            ("iOS", "Xbox Wireless Controller", 0, 0, "XboxOneGampadiOS"),
            ("iOS", "DUALSHOCK 4 Wireless Controller", 0, 0, "DualShock4GampadiOS"),
            ("iOS", "DualSense Wireless Controller", 0, 0, "DualSenseGampadiOS"),
            ("iOS", "Pro Controller", 0, 0, "SwitchProGamepadiOS"),
            ("iOS", "Joy-Con (L/R)", 0, 0, "SwitchProGamepadiOS"),
            ("iOS", "Joy-Con (R)", 0, 0, "iOSGameController"),
            ("HID", "Xbox Wireless Controller", 0x045e, 0x0b13, "XboxGamepadMacOSWireless"),
            ("HID", "Wireless Controller", 0x054c, 0x09cc, "DualShock4GamepadHID"),
            ("HID", "DualSense Wireless Controller", 0x054c, 0x0ce6, "DualSenseGamepadHID"),
            ("HID", "Pro Controller", 0x057e, 0x2009, "SwitchProControllerHID"),
            ("Android", "Xbox Wireless Controller", 0x045e, 0x0b13, "XboxOneGamepadAndroid"),
            ("Android", "Wireless Controller", 0x054c, 0x09cc, "DualShock4GamepadAndroid"),
            ("Android", "Pro Controller", 0x057e, 0x2009, "NintendoOnAndroidAxes"),
            ("Android", "Unheard Of", 0x1234, 1, "AndroidGamepadWithDpadAxes"),
        };
        foreach (var (system, product, vendor, number, layout) in pads)
        {
            var kind = system == "HID" ? "" : system + "GameController";
            var pad = Pads.Add(system, kind, product, vendor, number);
            Is($"{system}: {product} is {pad?.layout}", pad?.layout == layout);
            if (pad == null)
                continue;
            Pads.Push(pad, GamepadButton.LeftTrigger);
            yield return null;
            Is($"{system}: {product} feels its left trigger alone", pad.leftTrigger.isPressed && !pad.rightTrigger.isPressed);
            InputSystem.RemoveDevice(pad);
            yield return null;
        }
    }

    /// <summary>The bits that Android sends, with a cross that is a hat and one that is keys. The third product is one that the
    /// sample doesn't know: it shows what goes wrong without it.</summary>
    static IEnumerator CheckNintendoOnAndroid()
    {
        foreach (var (number, axes, feelsCross, feelsTriggers) in new[]
            { (0x2009, "0,1,11,14,15,16", false, true), (0x2009, "0,1,11,14", true, true), (0x2008, "0,1,11,14,15,16", false, false) })
        {
            var pad = Pads.Add("Android", "AndroidGameController", "Pro Controller", 0x057e, number, axes);
            SendKey(pad, DpadUp);
            yield return null;
            Is($"{pad.layout}: a cross of keys is felt: {feelsCross}", pad.dpad.up.isPressed == feelsCross);
            SendKey(pad, ButtonL2);
            yield return null;
            Is($"{pad.layout}: ZL is felt: {feelsTriggers}", pad.leftTrigger.isPressed == feelsTriggers && !pad.rightTrigger.isPressed);
            SendKey(pad, ButtonR2);
            yield return null;
            Is($"{pad.layout}: ZR is felt: {feelsTriggers}", pad.rightTrigger.isPressed == feelsTriggers && !pad.leftTrigger.isPressed);
            InputSystem.RemoveDevice(pad);
            yield return null;
        }
    }

    static unsafe void SendKey(Gamepad pad, int key)
    {
        using (StateEvent.From(pad, out var state))
        {
            var bytes = (byte*)StateEvent.From(state)->state;
            new Span<byte>(bytes, 32).Clear();
            bytes[key / 8] = (byte)(1 << key % 8);
            InputSystem.QueueEvent(state);
        }
    }

    static IEnumerator CheckInputInUse()
    {
        var lost = 0;
        Pads.OnLost(() => lost++);
        var one = InputSystem.AddDevice<Gamepad>();
        var two = InputSystem.AddDevice<Gamepad>();
        var keys = InputSystem.AddDevice<Keyboard>();
        yield return null;
        Pads.Choose();
        Is("no gamepad is in use before a press", Pads.InUse == null);

        Pads.Push(two, GamepadButton.South);
        yield return null;
        Pads.Choose();
        Is("the pressed one is in use", Pads.InUse == two && Pads.PlaysWithGamepad);

        Tilt(one, .1f);
        yield return null;
        Pads.Choose();
        Is("Gamepad.current follows a resting stick, ours doesn't", Gamepad.current == one && Pads.InUse == two);

        Tilt(two, 1);
        Tilt(one, 1);
        yield return null;
        for (var i = 0; i < 3; i++)
        {
            Pads.Choose();
            Is("two that are pushed don't take turns", Pads.InUse == two);
            yield return null;
        }

        InputSystem.RemoveDevice(two);
        Pads.Choose();
        Is("losing it in play pauses, and the other takes over", lost == 1 && Pads.InUse == one);

        Tilt(one, 0);
        yield return null;
        InputSystem.QueueStateEvent(keys, new KeyboardState(Key.W));
        yield return null;
        Pads.Choose();
        Is("a key takes over", !Pads.PlaysWithGamepad);
        InputSystem.RemoveDevice(one);
        Pads.Choose();
        Is("losing it unused doesn't pause", lost == 1 && Pads.InUse == null);
        InputSystem.RemoveDevice(keys);
    }

    static void Tilt(Gamepad pad, float far) => InputSystem.QueueStateEvent(pad, new GamepadState { leftStick = new Vector2(far, 0) });

    /// <summary>Android's back button is Escape, down and up within one frame. app-life.md says that a first one is missed: when this
    /// fails, the advice there is needless.</summary>
    static IEnumerator CheckBackButton()
    {
        foreach (var wasAsked in new[] { false, true })
        {
            var keys = InputSystem.AddDevice<Keyboard>();
            yield return null;
            if (wasAsked)
                _ = keys.escapeKey.wasPressedThisFrame;
            yield return null;
            InputSystem.QueueStateEvent(keys, new KeyboardState(Key.Escape));
            InputSystem.QueueStateEvent(keys, new KeyboardState());
            yield return null;
            Is($"Escape within a frame is felt: {wasAsked}", keys.escapeKey.wasPressedThisFrame == wasAsked);
            InputSystem.RemoveDevice(keys);
            yield return null;
        }
    }
}
#endif
