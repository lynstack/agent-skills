---
name: game-graphics-performance
description: Make a game draw fast enough on weak phones without looking worse, and prove both. Use this when a game stutters, runs hot or misses its frame rate because of graphics, when writing or slimming a shader, water, shadows, reflections, post-processing or particles for mobile, when defining quality settings or an automatic choice between them, and when benchmarking on a device or configuring Unity's URP for phones. Details are for Unity 6 with URP. Not for loading times or web pages, and not for how a game should look.
license: MIT
---

# Fast graphics that still look good

**Verified on:** Unity 6000.7, URP 17.7, forward rendering, Vulkan, one Android phone with a Snapdragon
685 (a budget chip, Adreno), one 3D scene seen from above with a surface that fills the screen; December 2026.
The whole of the work was also compared before and after on an iPhone 14 Pro Max and a Mac with an M1 Pro.
Mali and PowerVR were not measured: what the makers of chips say is in
[references/chips.md](references/chips.md). Every time in milliseconds here is an example from the budget
phone, unless it says otherwise: what is worth trying first, not what you will get.

**Versions move.** If the project has a newer version of something than the page names, read the changelog in
between before you use what the page says. What is deprecated by then, or has a named successor, is out: use the
successor, if the oldest version the project supports has it, and tell the user that the page is behind. In a project
with an older version, check first that what the page names exists there.

Most of a slow frame is usually work that nobody sees. Find that and remove it, and the picture stays as
it was. Lower what is seen only after that, and in the order in which players notice it least.

## 1. Fix the target before touching anything

- Write down for each quality level which class of device has to hold which frame rate with it: the
  lowest on the weakest phone you support, the middle one on a good phone. 60 frames a second are
  16.7 ms, 30 are 33.3 ms. An average just below that isn't enough: at 16.2 ms many frames still came late,
  at 15 it held in a short run.
- **Keep a reserve for heat.** For long sessions Unity
  [advises](https://unity.com/en/how-to/best-practices-for-profiling-game-performance) to leave about 35 % of the
  frame idle: 22 ms of work at 30 frames a second, 11 at 60. It calls the second hard to reach on many phones, so
  decide whether the weakest ones get a steady 30 or 40 instead.
- Think in milliseconds, not in frames per second: 3 ms are 3 ms at any rate, so they can be added up.
- Get the weakest phone. A desktop, an emulator and a good phone each hide what matters.

## 2. Measure, then name the part that costs

Build one command that runs the same heavy scene in the built app on the device, at a given quality, and
prints the GPU time, the CPU time of each thread, the slowest 1 %, draw calls, triangles and garbage per
frame. [references/measuring.md](references/measuring.md) says how, and what makes such numbers lie.

1. **CPU or GPU?** The longer of the two decides. Shader work can't help a frame that waits for the CPU.
2. **Pixels or something else?** Render with half of the pixels. Twice that time less the full time is what
   doesn't depend on pixels: with 45 ms in full and 31 with half, 17 are triangles, shadow casters and
   the like, and 28 are fragment shaders, full-screen passes and overdraw. Go for the larger part.
3. **Which part?** Run the same scene without one part at a time: the water, the shadows, the
   reflections, the particles, the post-processing, all of the 3D view. The difference is what it costs.
   Do this before you form a theory: the part that looks expensive often isn't.
4. **Real play too.** Times from a made-up heavy scene don't scale to a real level, in either direction.
   Measure one of those as well, and judge the target by it.
5. **For half an hour.** A phone that is fast for two minutes may be slow after ten:
   [the long test](references/measuring.md#the-long-test).

**No device at hand?** Do step 3 only, compare the pictures, and report the gain as not measured. Don't lower
what is seen on a guess.

## 3. Remove what nobody sees

In this order, as the first ones cost nothing in looks. Measure after each, and keep a change only if it
pays.

| Waste | What it cost on that phone | Instead |
| --- | --- | --- |
| The system turns each frame of a game held sideways | the GPU did it, for every frame | let the game draw it turned ([Unity](references/unity-urp.md#settings)) |
| A general library function where one case is needed | shadows on the middle level: over 30 ms | your own with the one filter you use ([Unity](references/unity-urp.md#shadows)) |
| Code in a shader for something rarely on screen, skipped by a branch | 28 → 16 ms on the lowest level | a variant that is on only while it is seen ([shaders](references/shaders.md#what-a-shader-holds)) |
| Powers and logarithms for each pixel in the tone curve | about 3 ms | one fitted fraction ([shaders](references/shaders.md#colour-without-a-pass)) |
| Lights that are off, still computed for each pixel | 3 ms | fewer, for each vertex where triangles are small |
| Several reads of a texture where one looks the same | with the shadows above: 88 → 45 ms | [shaders](references/shaders.md#texture-reads) |
| Depth and colour copies, HDR, passes nothing uses | not measured alone | turn them off |

Also look at what is drawn in which order, at cut-outs and at a depth prepass: on phones, habits from the
desktop cost here ([chips](references/chips.md#the-order-of-drawing)).

**Gains differ from chip to chip**, even between two of one maker
([three devices compared](references/measuring.md#one-change-three-devices)). Work on the weakest phone, and claim
a gain only for what you measured.

## 4. Then lower what is seen least

1. **Pixels of the 3D view**, capped by their number and not by a share of the screen, as phones differ
   widely in resolution. Draw text and buttons at full resolution, and hardly anybody sees it. Half of the
   pixels took that game from 45 to 31 ms. One studio found that resolution also
   [heats a phone](https://developer.android.com/stories/games/netmarble-got-adpf) far more than shadows or
   textures do.
2. **What is seen indirectly**: coarser models in shadows and reflections, a reflection at a third of the
   size, a smaller shadow map.
3. **Passes over the whole screen**: do bloom at a quarter of the size, then drop it. Do colours in the
   shaders themselves, so that the game keeps its mood without a pass. That isn't free either: measure both.
4. **Amount**: fewer particles, but stronger ones, so that an effect that tells the player something
   stays as readable. Fewer triangles on land and small things: that gained 5 ms in a crowded scene, but
   little over 1 in ordinary play, so don't give up the hero's details for it.
5. **What the player looks at, last**: the hero, enemies, warnings. Keep these in full on every level.

Whatever tells the player something is not decoration: it has to survive on the lowest level, in another
form if need be. A dark spot under an object can stand for its shadow.

Then give each device the best level it can hold: [references/quality-levels.md](references/quality-levels.md)
has the levels, the light form between them, and an automatic choice that doesn't flicker or get stuck.

## 5. Prove that it still looks the same

"It looks the same to me" on one screenshot misses the sunset, the storm and the boss.

- Take the same pictures before and after from a fixed list: each place, time of day, weather, effect and
  quality level, with a fixed seed and clock. Compare them by code: the share of pixels that differ by more
  than an eye notices. Then look at the worst ones yourself, at the size of a phone.
- State both results with the change: the milliseconds, and how much of the picture changed.
- Look at the built app on the device, not at the editor. Missing shader variants, half precision and
  texture compression show only there.

## Smooth is more than fast

- **Motion that jitters at a full frame rate**: the time measured between two frames wavers by
  milliseconds although the display shows them evenly. Move things by whole display intervals, taken from
  the median of the last 30 or so frames, and let the rest flow in slowly.
- **Short frames between long ones** look worse than an even lower rate. Let the system pace them: in Unity
  *Optimized Frame Pacing* for Android. In one Unity game the share of slow sessions fell
  [from 40 to 10 %](https://developer.android.com/stories/games/swappy). A 90 or 120 Hz screen can also show an even
  45 or 40.
- **Game rules in fixed steps** need drawing between the last two steps, or everything moves in jerks.
- **A stall the first time something appears** is often a shader being built, up to a second on a weak
  phone. Draw a speck of every variant while
  the screen is covered, and the variants of the levels that an automatic choice may switch to.
- **A hitch every few seconds** is often garbage: let nothing that runs in each frame allocate. Keep pools and
  buffers, and print the bytes per frame in the benchmark.

## Report

Give the device, the scene, the quality level, before and after in milliseconds, how the picture was
compared, and which kinds of device nobody tried.
