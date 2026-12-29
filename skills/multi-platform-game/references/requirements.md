# Minimum requirements

**Verified on:** Unity 6000.7.1f1, `com.google.ads.mobile` 11.8.0; the manifest of one finished Android bundle was read.
Rules of the stores and of the engine were read in December 2026. No minimum was raised in a released game, and no
device was excluded in a store.

## Three limits, not one

| Limit | Who sets it | Example, December 2026 |
| --- | --- | --- |
| **Can be installed** | the highest minimum among engine, SDKs and your own calls | [Unity 6000.7](https://docs.unity3d.com/6000.7/Documentation/Manual/system-requirements.html): Android 8 with OpenGL ES 3.1 and 1 GB of memory, iOS 16 with an A9, macOS 12. [AdMob](https://developers.google.com/admob/unity/quick-start): Android 7, iOS 13 |
| **Plays well** | your measurements | the weakest device that holds the frame rate you promise, without running out of memory |
| **Accepted by the store** | the store | the *target* version on Android and the SDK of the build on iOS. Neither says anything about old devices |

The engine's minimum says that the game starts, not that it can be played. Leaving the setting at the lowest value
is a promise to devices that nobody has tried. The usual mistake is to take the first limit for the second.

## Choose it

1. Write down the first limit: engine, each SDK, each call of your own that needs a newer system.
2. Find the weakest device it lets in, and measure there: frame rate, memory at the worst moment, time to load. If you
   can't get one, estimate, and say that it is an estimate: compare its graphics chip in one public benchmark with the
   weakest device you measured, and the memory a build takes over all levels (`footprint -p <pid>` on a Mac) with the
   limit for an app on that device. On iOS that is far below the memory it has: about 1.4 GB of the 2 GB in an iPhone 8
   ([reported](https://stackoverflow.com/a/15200855), not measured by us). On a device you do have, `os_proc_available_memory()`
   says how much is left. This way of estimating was used once and never compared with the real device.
3. Between the two, either make the game run there (a cheaper level of quality) or keep these devices out.
4. Weigh it with numbers of your own players once there are any, from the store or your analytics. Before that, public
   figures for the countries you sell in: worldwide ones hide a lot.

**The choice is the user's**, as it decides who can buy the game. Show what each step costs and saves. Raise a minimum for
a reason you can name: a call you need, a device that fails, an SDK that asks for it. "Newer is better" is none.

## A version of the system says little about speed

- **iOS**: [iOS 16](https://support.apple.com/en-us/103267) still runs on an iPhone 8 and on iPads that are older and slower
  than it. An iPad may be the weakest device you support, with the most pixels.
- **Android**: a cheap new phone can have a newer system than a fast old one. Keep devices out by memory or
  chip, not by raising the version.

## Keep devices out

- **App Store: decide before the first release.** `UIRequiredDeviceCapabilities` can ask for a chip, such as
  `iphone-ipad-minimum-performance-a12`. An update may only keep or relax what is asked for, never add to it
  ([documented](https://developer.apple.com/documentation/bundleresources/information-property-list/uirequireddevicecapabilities)).
  Afterwards the way left is a higher minimum version of iOS. Which devices remain:
  [Apple's list](https://developer.apple.com/support/required-device-capabilities/).
- **Google Play: also after the release.** *Reach and devices > Device catalog* excludes single models, or all below an amount of
  memory or with a certain chip ([documented](https://support.google.com/googleplay/android-developer/answer/7353455)). The
  rule counts the memory the system reports, which is less than what is printed on the box. That page doesn't say what
  becomes of people who have the game already: tell the user before a released game excludes anything.
- **The manifest** keeps devices out too, wanted or not: each `<uses-feature>` that is required hides the game from those
  without it. Unity adds one for OpenGL ES. A permission can
  [imply one](https://developer.android.com/guide/topics/manifest/uses-feature-element#permissions), such as `CAMERA` a camera.

## Raising it later

- Players below the new minimum keep the version they have and get no more updates. With anything online, the old version has to go
  on working with the server, or tell them kindly.
- Take out what only the old systems needed: checks for the version, second ways, workarounds.
- An update of the engine or an SDK can raise the first limit by itself. Compare it at each update, and tell the user
  before you follow.

## Check

- Read it **in the finished build**, not in the settings, as packages change it. iOS: `MinimumOSVersion` and
  `UIRequiredDeviceCapabilities` in `Info.plist`. Android, with the `bundletool` that Unity brings along, in
  `PlaybackEngines/AndroidPlayer/Tools` in the folder of the editor:

  ```bash
  java -jar bundletool-all-1.17.2.jar dump manifest --bundle game.aab | grep -E 'uses-sdk|uses-feature|uses-permission'
  ```

- The store page, the website and the documentation name the same minimum.
- Calls that need a newer system than the minimum are guarded, and the way without them was tried on the oldest one.
  A simulator of the oldest iOS shows whether it starts, not how fast it is.
