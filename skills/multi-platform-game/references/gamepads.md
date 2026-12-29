# Gamepads

**Verified on:** Unity 6000.7.1f1 with Input System 6.7.0. The code below was compiled, and run in the editor with virtual devices.
On real hardware only a lone right Joy-Con was tried. Documentation read in December 2026.

- [Which one is in use](#which-one-is-in-use)
- [What is written on the button](#what-is-written-on-the-button)
- [Menus without a pointer](#menus-without-a-pointer)
- [Changing buttons](#changing-buttons)
- [What Unity gets wrong or doesn't know](#what-unity-gets-wrong-or-doesnt-know)
- [Test without hardware](#test-without-hardware)

## Which one is in use

The one on which a button was pressed or a stick clearly pushed last. `Gamepad.current` is the one that *reported*
last, which may be a resting stick or a motion sensor.

```csharp
static Gamepad inUse;                                  // null until one is really used
static bool playsWithGamepad;                          // decides over prompts, pointer and touch controls
static System.Action onLost;                           // pauses the game and says why

static void ChooseInput()                              // once a frame, before anything reads it; for one player
{
    if (inUse != null && !inUse.added)
    {
        inUse = null;
        if (playsWithGamepad)                          // one that lies unused may switch itself off
            onLost?.Invoke();
    }
    if (inUse == null || !IsTouched(inUse))            // while one is pushed, another can't take over
        foreach (var pad in Gamepad.all)
            if (IsTouched(pad))
                inUse = pad;
    if (inUse != null && IsTouched(inUse))
        playsWithGamepad = true;
    else if (IsOtherTouched())
        playsWithGamepad = false;
}

static bool IsTouched(Gamepad pad)
{
    foreach (var control in pad.allControls)
        if (control is ButtonControl button && !button.synthetic && button.wasPressedThisFrame)
            return true;
    return pad.leftStick.ReadValue().magnitude > .5f || pad.rightStick.ReadValue().magnitude > .5f;
}

static bool IsOtherTouched() =>
    Touchscreen.current != null && Touchscreen.current.primaryTouch.press.wasPressedThisFrame
    || Keyboard.current != null && Keyboard.current.anyKey.wasPressedThisFrame
    || Mouse.current != null && (Mouse.current.leftButton.wasPressedThisFrame || Mouse.current.delta.ReadValue().magnitude > 3);
```

`PlayerInput` does this by itself for one player, if the actions have control schemes. A trigger that drifts a little can
make it switch too, which cancels what is being held (*documented*). Then turn *Auto-Switch* off and decide as above.

## What is written on the button

Unity names buttons by **place**: `buttonSouth` is the lowest of the four on every gamepad. What is written there
differs, and so does the habit:

| | South | East | West | North | Confirm |
| --- | --- | --- | --- | --- | --- |
| Xbox, most others | A | B | X | Y | South |
| PlayStation | cross | circle | square | triangle | South |
| Nintendo | B | A | Y | X | East, where A is |

- Put actions in play on places, as the thumb learns a place. Put confirm and back where the maker's own
  menus have them. (Apple's guidance: A confirms, B goes back, the shoulders change sections, Menu pauses.)
- Show signs, not names, and those of the gamepad in use. Steam Deck's review demands that prompts match the input,
  with no keys shown while a gamepad is used
  ([rules](https://partner.steamgames.com/doc/steamdeck/compat)).
- Tell the family by the class (`XInputController`, `DualShockGamepad`, `SwitchProController`), then by words in
  `description.product` and `description.manufacturer`, then by `vendorId` in `description.capabilities`: Microsoft 0x045e,
  Sony 0x054c, Nintendo 0x057e. iOS gives no number, only a name (*seen*). For an unknown one draw four dots with
  one bright: a wrong letter is worse than none.
- Those three classes exist on every platform. The ones whose names end in `HID` exist only on computers and in the
  editor: a build for phones that names one doesn't compile.
- **On Steam** a gamepad may reach the game as an Xbox one, whatever it is, as Steam Input stands in between. Ask
  Steam for the real kind and its signs
  ([documented](https://partner.steamgames.com/doc/features/steam_controller/steam_input_gamepad_emulation_bestpractices)).
- Draw the signs yourself, or use a set whose license allows it. On iOS and macOS the system has symbols
  ([`sfSymbolsName`](https://developer.apple.com/documentation/gamecontroller/gccontrollerelement/sfsymbolsname)), which
  also follow buttons that the player swapped in the system's settings.

## Menus without a pointer

Unity UI's automatic navigation works for simple pages. For free layouts, a frame of your own that goes from
button to button needs these rules (*seen*, each after a complaint or a failed test):

- **What can be reached** is what a finger could press: visible, not covered, large enough. Ask by casting a ray at
  its middle. What lies in a list out of sight counts too, and is scrolled into view.
- **The next one** is the nearest in that direction, measured between edges and not middles, with distance to the
  side counting about three times. With middles, a wide button right below loses to a small one farther away.
- **The stick**: a direction starts at half of its way and ends at a third, and near a diagonal it keeps the last one, or
  a trembling thumb makes two steps. A held direction repeats after 0.4 s, then every 0.13 s.
- It **starts** at the page's main button, and stays at the same button, by name, when the page is built again.
- The shoulders turn tabs, the second stick scrolls, left and right move a slider.
- **Ignore the confirm button for the first 0.4 s** of a page that opens during play: the thumb was firing.
- Hide the pointer while a gamepad is used. A mouse that is really moved brings it back.
- The frame has a light and a dark line, to be seen on any ground.

Xbox's guideline asks for the same: all menus by digital input alone, in a predictable order
([112](https://learn.microsoft.com/gaming/accessibility/xbox-accessibility-guidelines/112)).

## Changing buttons

- Choose an action, then press the new button. If another action has it, the two swap, and a line says so: nothing is
  left without a button by accident.
- Many games keep pause, confirm and back fixed, so that nobody loses the way back to this page. Xbox's guideline wants
  more: any action on any input, those three too, and each axis of a stick to turn round
  ([107](https://learn.microsoft.com/gaming/accessibility/xbox-accessibility-guidelines/107)). If you go that far, add
  a way back that always works, such as a reset by touch or mouse.
- Waiting for a button ends by itself after some seconds.
- Keep only what differs from the standard, with the settings. What can't be read counts as the standard.
- Holding, pressing fast and pressing two at once stay hard whichever button they are on: offer another way.

## What Unity gets wrong or doesn't know

| Gamepad | What happens | What to do |
| --- | --- | --- |
| Switch Pro on iOS | before Input System 1.20, South was East (*its changelog*) | update, and drop your own correction |
| Switch Pro on a computer, by cable | the manual says it doesn't work, the changelog of 1.4 that it was fixed | try it before you tell players |
| Switch Pro on Android | ZL and ZR are the keys 104 and 105 there, while Unity reads an axis | the layout below |
| Joy-Cons on Mac and Windows | not supported (*documented*) | leave them out, or read their reports yourself |
| Both Joy-Cons on iOS | one full gamepad, `Joy-Con (L/R)`, taken for a plain one: A and B change places, X and Y too | the matcher below |
| One Joy-Con on iOS | counts as a gamepad with wrong buttons | read it with Apple's framework in a small plugin, and give Unity's one a layout that is no gamepad |
| Rumble | on Android from Unity 6000.6, on iOS from 6000.7; PlayStation by Bluetooth not on computers (*documented*) | stop it on pause, on a lost focus and on a change of gamepad (`InputSystem.ResetHaptics`), and never let it alone tell something |

**Two devices for one gamepad** is what to suspect when prompts flicker, menus jump or one press counts twice. Log
`InputSystem.devices` with their layouts.

```csharp
[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
static void KnowNintendo()
{
#if UNITY_IOS || UNITY_EDITOR
    // both Joy-Cons together, named by letter and not by place, like the Pro Controller
    InputSystem.RegisterLayoutMatcher("SwitchProGamepadiOS", new InputDeviceMatcher()
        .WithInterface("iOS").WithDeviceClass("iOSGameController").WithProduct(@"Joy-Con \(L/R\)"));
#endif
#if UNITY_ANDROID || UNITY_EDITOR
    // the Pro Controller: its triggers are bits of the keys 104 and 105, not axes; its cross is a hat or keys, by the phone
    foreach (var cross in new[] { "Axes", "Buttons" })
        InputSystem.RegisterLayout(@"{ ""name"": ""NintendoOnAndroid" + cross + @""", ""extend"": ""AndroidGamepadWithDpad" + cross + @""", ""controls"": [
            { ""name"": ""leftTrigger"", ""layout"": ""Button"", ""format"": ""BIT"", ""offset"": 12, ""bit"": 8, ""sizeInBits"": 1 },
            { ""name"": ""rightTrigger"", ""layout"": ""Button"", ""format"": ""BIT"", ""offset"": 12, ""bit"": 9, ""sizeInBits"": 1 } ] }");
    InputSystem.RegisterLayoutMatcher("NintendoOnAndroidAxes", new InputDeviceMatcher()
        .WithInterface("Android").WithDeviceClass("AndroidGameController")
        .WithCapability("vendorId", 0x057e).WithCapability("productId", 0x2009));
    InputSystem.onFindLayoutForDevice += (ref InputDeviceDescription device, string layout, InputDeviceExecuteCommandDelegate _) =>
        layout == "NintendoOnAndroidAxes" && !HasHat(device.capabilities) ? "NintendoOnAndroidButtons" : null;
#endif
}

[System.Serializable]
class Abilities
{
    public int[] motionAxes;
}

static bool HasHat(string capabilities)                // Android's axes 15 and 16
{
    var axes = JsonUtility.FromJson<Abilities>(capabilities).motionAxes;
    return axes != null && System.Array.IndexOf(axes, 15) >= 0 && System.Array.IndexOf(axes, 16) >= 0;
}
```

Neither was tried with a real one, only with the names and bits that the systems send. Android's own advice is to accept both forms, as gamepads differ: a key and an axis for
the triggers, a hat and keys for the cross
([page](https://developer.android.com/develop/ui/views/touch-and-input/game-controllers/controller-input)).

## Test without hardware

The editor knows the layouts of all systems, a built app only its own. So announce each gamepad in the editor in the
words that a system uses, and look at what comes out:

```csharp
static Gamepad Announce(string system, string kind, string product, int vendor = 0, int number = 0,
    string axes = "0,1,11,14,15,16,22,23")             // Android's; without 15 and 16 the cross is keys
{
    var device = InputSystem.AddDevice(new InputDeviceDescription
    {
        interfaceName = system,                        // "iOS", "Android", "HID"
        deviceClass = kind,                            // "iOSGameController", "AndroidGameController", ""
        product = product,
        capabilities = vendor == 0 ? null : $"{{\"vendorId\":{vendor},\"productId\":{number},"
            + $"\"inputSources\":16778513,\"motionAxes\":[{axes}],\"usage\":5,\"usagePage\":1,\"inputReportSize\":64}}",
    });
    return device as Gamepad;                          // null: Unity takes it for something else
}

static void Press(Gamepad pad, GamepadButton button)   // the state holds until the next one is sent
{
    using (StateEvent.From(pad, out var state))
    {
        pad[button].WriteValueIntoEvent(1f, state);
        InputSystem.QueueEvent(state);
    }
}
```

Names to try: `Xbox Wireless Controller` (0x045e, 0x0b13), `DUALSHOCK 4 Wireless Controller` on iOS and only `Wireless
Controller` elsewhere (0x054c, 0x09cc), `DualSense Wireless Controller` (0x054c, 0x0ce6), `Pro Controller` and `Nintendo Switch Pro Controller` (0x057e, 0x2009),
`Joy-Con (L/R)`, `Joy-Con (R)`, and one that nobody knows.

For menus, start at the page's first button and follow all four directions from each button found. Whatever a finger
could press and no direction leads to is an error. Pull the gamepad out in the middle of a fight, too.
