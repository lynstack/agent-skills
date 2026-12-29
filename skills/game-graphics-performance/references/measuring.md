# Measuring a frame

**Verified on:** Unity 6000.7 with Vulkan on one Android phone (Snapdragon 685) and Metal on an iPhone 14
Pro Max and a Mac with an M1 Pro, December 2026. The rules hold for any engine; the names are Unity's.

## A benchmark worth having

- **In the built app, in place of the game**, started with an option: an environment variable on a
  computer, an extra of the intent on Android. A list of variants in one run makes them comparable.

  ```bash
  adb shell am start -S -n <package>/<activity> --es BENCH medium,low,low-water
  adb logcat -s Unity | grep BENCH
  ```

- **The same heavy scene each time**: a fixed seed, a fixed time step for the game, a camera that stands
  still, a steady number of units that fire, burn and die. Also a real level in the middle of a
  fight, because a made-up scene misses what designers put there.
- **Parts that can be left out by name**, so that "low-water" is the lowest level without its water. Read
  the option in one place, where the settings of a level are made.
- **Warm up** for 120 frames or so, then measure at least 240. Report the mean, the slowest 1 % and the
  worst; report the worst of the warm-up apart, as it shows shaders being built.
- **Let it run free**: vertical sync off and the target frame rate far above the display's. Phones may hold
  the rate down all the same, so go by the time of the GPU and of the threads, not by frames per second.
- **It must not save anything**: a benchmark that sets the quality through the game's own settings leaves
  the last one it measured as the player's choice.

## Trying a change quickly

A full build and install for each idea takes minutes and tempts you to guess. Build only the changed shaders
into an asset bundle, push it to the phone, and let a development build load it in place of its own: 2 minutes
instead of 7 in one project. The loader is a tool for the day: don't commit it. Measure the final change
again in a normal build.

**The version before**, for a fair comparison with today's benchmark: a second working copy of the
repository at the old commit, with a copy of Unity's `Library` folder, which saves the long import. On a Mac,
`cp -cR` makes that copy at once and without taking space.

## Reading it

| You see | It means |
| --- | --- |
| GPU time well above the CPU threads | go for pixels, passes and shaders |
| render thread long, GPU short | too many draw calls or state changes: instance, batch, share materials |
| main thread long | game code, or culling and animation. Not a matter of shaders |
| garbage above 0 in a quiet scene | something allocates in each frame |
| half of the pixels, nearly half of the time | bound by fragments. In between: twice the half less the full is the part that isn't |

## The long test

Play or run a heavy level for 30 minutes on a real phone, without a charger, and note the frame time, the
resolution and the heat each 10 seconds. Google asks for
[15 minutes at least](https://developer.android.com/games/optimize/adpf/best-practices-adpf). One game that ran at
60 frames a second on a Pixel 6 [fell to 32](https://developer.android.com/stories/games/lineagew-adpf), with the
limit of heat reached after 4 minutes. On Android,
[`getThermalHeadroom`](https://developer.android.com/games/optimize/adpf/thermal) gives the heat as a number: 1.0 is
where the system slows the phone down hard. It is only the end of such a run that says whether a level holds.

## One change, three devices

The same work, mostly on shaders and shadows, in one heavy scene, as GPU time:

| | Lowest level | Middle | High |
| --- | --- | --- | --- |
| Snapdragon 685 | 28 → 15 ms, -46 % | 120 → 45 ms, -63 % | not compared |
| iPhone 14 Pro Max | 1.2 → 0.8 ms, -32 % | 3.5 → 2.5 ms, -29 % | -9 % |
| Mac, M1 Pro | no change | 2.0 → 1.6 ms, -19 % | -10 % |

Nothing got slower, but one device didn't predict another. Only the budget phone needed it.

## What makes numbers lie

- **Heat.** A warm phone is slower, by more than many a change gains. Measure before and after in one
  session, in the order A, B, A. If the two A differ, wait and repeat. For small gains, take four rounds and swap the
  order in each: that made 5 % readable where single runs differed by 1 to 4 %.
  For comparisons, Android 11 and later can hold
  [a steady speed](https://developer.android.com/games/optimize/adpf/fixed-performance-mode):
  `adb shell cmd power set-fixed-performance-mode-enabled true`, and `false` afterwards. It isn't the speed
  that players get, and the phone can still overheat, so let it cool down first.
- **The screen is off, or dims.** The app is paused or slowed. Keep the screen on.
- **A development build** adds cost to the CPU, hardly to the GPU. Compare like with like.
- **The timer itself.** Unity's `FrameTimingManager` *(documented,
  [reference](https://docs.unity3d.com/ScriptReference/FrameTimingManager.html))*: results come four frames
  late; 0 means that there is no measurement, as on WebGL; on Metal the GPU time may be longer than the
  frame; in a release build it needs *Frame Timing Stats* in the player settings.
- **A phone locked to its display** shows the display's time, not yours: an iPhone read 16.68 ms for every
  level and version. Time pictures drawn into a texture, as in the next point.
- **Without a window** the GPU's counter read far too low (seen on a Mac). Instead, draw into a texture:
  wait for the GPU, draw the same frame 4 times and wait, draw it 16 times and wait. The difference
  divided by 12 is the cost of one frame, free of what the waiting itself costs. Wait by asking for one
  pixel back.
- **Parts overlap.** Without the water, what lay under it is drawn. The parts don't add up to the whole:
  use them to rank, and measure the real change again.
- **An emulator** says nothing about speed.

## On Android

- **Before a release on Google Play**: a session counts as
  [slow](https://developer.android.com/google/play/vitals/slow-session.md) when more than a quarter of its frames
  take 50 ms or longer, counted after the first minute. Google says that Play will steer players away from
  games that can't reach 20 frames a second on their phone.
- `adb shell dumpsys SurfaceFlinger` shows for the game's layer whether it is composed by the *DEVICE*,
  which is free, or the *CLIENT*, which takes the GPU from the game.
- A Unity build for Android stops the running `adb`: connect again after it.
- On a Mac with Apple silicon, the emulator hung with Vulkan on the Mac's own graphics, even with an empty
  project. `-gpu swiftshader` runs, at a few frames a second: good for looks and touch only.
