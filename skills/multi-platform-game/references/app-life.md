# The life of an app

**Verified on:** Unity 6000.7.1f1 on one iPhone, one Android phone and a Mac; documentation read in December 2026.

## Leaving and coming back

- Use both `OnApplicationPause` and `OnApplicationFocus`: which one comes, and in which order, differs. Remember that
  the app was left, so that it counts once.
- **Save, and stop the sound, at once.** No further frame may follow, and the system may end the app without
  `OnApplicationQuit`.
- A lost focus isn't always a leaving player: an ad, the keyboard on the screen
  ([Android](https://docs.unity3d.com/ScriptReference/MonoBehaviour.OnApplicationPause.html)) and a question of the system take it
  too. In a window on a computer, decide whether the game goes on.
- Back in the game, wait on the pause page. Nobody comes back with their thumbs in place.
- What was already decided counts: a won fight isn't lost because a call came before the last picture.

## Back

- Android's back button and gesture arrive as **Escape** (*documented*). On each page it does what the page's own way
  back does; in play it pauses; on the first page it sends the app to the background, as in other apps:
  `activity.Call<bool>("moveTaskToBack", true)` on `currentActivity` of `com.unity3d.player.UnityPlayer`.
- It is pressed and let go within one frame. The Input System misses such a press on a key that nobody has asked for
  yet (*seen, and still so in the source of 6.7*). So ask once for `escapeKey.wasPressedThisFrame` when a keyboard is
  added.
- For an app that targets Android 16, the system no longer sends the old key
  ([documented](https://developer.android.com/about/versions/16/behavior-changes-16)). Unity's setting for the new way is
  `PlayerSettings.Android.predictiveBackSupport`: turn it on, and try the gesture on Android 16.
- iOS has no such button: every page needs its own.

## Vibration

- `Handheld.Vibrate` is one long buzz whose length the system decides. It is wrong for a hit. Short taps need the
  system's own calls: `UIImpactFeedbackGenerator` on iOS, `VibrationEffect` on Android.
- Ten hits in a few frames are one tap: leave at least 0.1 s between two.
- It has a switch in the settings, and never tells something alone.

## What only one system has

- A quit button belongs on a computer and nowhere else.
- Links to a store, a rating, achievements, ads: hide the button where there is nothing behind it.
- The country, the time zone and the language come from different places on each system. On Android the country
  belongs to the language.

## Before a store

| Store | Rule, as of December 2026 |
| --- | --- |
| Google Play | new apps and updates [target Android 16](https://support.google.com/googleplay/android-developer/answer/11926878), since August 31, 2026; for Android TV, 14 is enough |
| Google Play | native code supports [memory pages of 16 KB](https://developer.android.com/guide/practices/page-sizes); from February 1, 2027 updates without it can't be released |
| App Store | no duty, but for the badge that gamepads work: `GCSupportsControllerUserInteraction` and `GCSupportedGameControllers` in `Info.plist` |
| Steam Deck | all content by its controls without a change of settings, matching prompts, a keyboard on the screen where one types |

Dates move: read the page before you rely on one.

**The Android emulator** on a Mac with Apple silicon stopped at the launch screen with Vulkan; `-gpu swiftshader`
helped (*seen*). It says nothing about speed.
