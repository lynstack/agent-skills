# Unity 6 with URP on phones

**Verified on:** Unity 6000.7, URP 17.7, forward rendering, Vulkan, one Snapdragon 685; documentation read
in December 2026. Look at the page for your version: names of settings change.

## Contents

- [Settings](#settings)
- [Colours inside the tile](#colours-inside-the-tile)
- [Shadows](#shadows)
- [Shader variants](#shader-variants)
- [Drawing many things](#drawing-many-things)

## Settings

*Documented* unless marked. Start with
[Configure for better performance](https://docs.unity3d.com/Manual/urp/configure-for-better-performance.html).

- **Turned by the game, not by the system**: `PlayerSettings.vulkanEnablePreTransform = true`. Without it,
  Android may turn every frame of a game held sideways, and it can use the GPU for that, as it did on the
  measured phone (*seen* in `dumpsys SurfaceFlinger`). Google
  [measured](https://android-developers.googleblog.com/2020/02/handling-device-orientation-efficiently.html)
  1 to 3 ms a frame on a Pixel 4 XL, and an app can't ask whether the turn is free.
- **Frame rate**: on Android and iOS,
  [`vSyncCount` is always ignored](https://docs.unity3d.com/ScriptReference/QualitySettings-vSyncCount.html): set
  `Application.targetFrameRate`, as its default of -1 means 30 there. On a computer it is the other way
  round: with vertical sync on, the target is ignored.
- **Depth texture and opaque texture**: off, unless a shader reads them. Each is a copy in every frame.
- **HDR**: off on the lowest level. Bloom needs it on the others.
- **Bloom**: without high-quality filtering, from a quarter of the size.
- **Render scale**: set it from the number of pixels, `min(1, sqrt(wanted / (width * height)))`, whenever
  the size of the screen changes. The interface in an overlay canvas stays sharp.
- **Store actions**: *Auto* or *Discard*.
- **One shadow cascade** for a camera that sees a small area, with the shadow distance fitted to the view.
- **The same settings for each pipeline asset by a script** and not by hand, so that a setting that comes
  back with an update is noticed.

- **Optimized Frame Pacing**: on, for Android.
- **GPU Resident Drawer** needs Forward+ or Deferred+ and may slow older phones down, says
  [Unity](https://docs.unity.com/en-us/engine/6000.7/manual/analysis/mobile-performance-optimization/mobile-optimize-rendering).
  Measure it on the weakest one.
- **Read/Write** on a texture keeps a second copy in memory: off.

## Colours inside the tile

*Documented, not tried here.*
[On-tile post-processing](https://docs.unity.com/en-us/engine/6000.7/manual/post-processing-and-full-screen-effects/urp/on-tile-post-processing)
does colour grading, tone curve, vignette, dithering and grain without leaving the tile. Bloom isn't among them. It
needs *Tile-Only Mode*, and for that Unity's
[page](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/in-urp/on-tile-rendering.md)
rules out MSAA, HDR, another render scale, several cameras in a stack, and the depth and opaque textures. So it
competes with fewer pixels: measure both. Without that mode it falls back to a normal copy and looks the
same, so check in the Render Graph Viewer, on the phone.

## Shadows

URP's documentation gives *Low*, 4 reads, for phones. On the measured phone that wasn't enough: even at *Low*, reading
the shadow took more than 30 ms a frame. The setting doesn't take the other filters out of the shader: outside
XR, URP 17.7 keeps them all and chooses while it runs (`SupportsPerLightSoftShadowQuality` in `ShadowUtils.cs`). A
function with only the filter in use looked the same: in 182 pictures before and after, nothing to see on the
middle level, and under 1 % of a picture changed on the high one, at the edges of shadows.

```hlsl
// One cascade, main light, 4 reads. For a pipeline asset with one cascade and soft shadows allowed.
half SunShade(float3 positionWS)
{
    #if _MAIN_LIGHT_SHADOWS
    float3 at = mul(_MainLightWorldToShadow[0], float4(positionWS, 1)).xyz;
    half4 s;
    s.x = SAMPLE_TEXTURE2D_SHADOW(_MainLightShadowmapTexture, sampler_LinearClampCompare, at + float3(_MainLightShadowOffset0.xy, 0));
    s.y = SAMPLE_TEXTURE2D_SHADOW(_MainLightShadowmapTexture, sampler_LinearClampCompare, at + float3(_MainLightShadowOffset0.zw, 0));
    s.z = SAMPLE_TEXTURE2D_SHADOW(_MainLightShadowmapTexture, sampler_LinearClampCompare, at + float3(_MainLightShadowOffset1.xy, 0));
    s.w = SAMPLE_TEXTURE2D_SHADOW(_MainLightShadowmapTexture, sampler_LinearClampCompare, at + float3(_MainLightShadowOffset1.zw, 0));
    half lit = dot(s, .25);
    // nothing beyond the reach of the shadow map is in the shade
    return at.z <= 0 || at.z >= 1 ? 1 : lerp(1, lit, (half)_MainLightShadowParams.x);
    #else
    return 1;
    #endif
}
```

- The shader still needs `#pragma multi_compile _ _MAIN_LIGHT_SHADOWS`, and has to call `GetMainLight()` without a
  shadow coordinate, or the library's function runs as well.
- URP's fade at the end of the shadow distance is gone: fit the distance so that nobody sees the edge.
- *Not tried*: `#define _SHADOWS_SOFT_LOW 1` before URP's includes should leave only that filter in, with
  less code of your own.

These names are internals of URP: after an update, compile, and compare the pictures. Other functions of the
library that serve every case, such as those for lighting with many lights, are worth the same look.

## Shader variants

- **`multi_compile` for what the game switches while it runs, `shader_feature` for what materials decide.** A
  build leaves out the variants of the second kind that it finds no use for. A material made while the game
  runs isn't seen by the build, so its look can be missing in the app and fine in the editor (*seen*).
- The same goes for instancing: keep a material with instancing turned on that the build can find for each
  shader that is drawn that way.
- Add `_fragment` or `_vertex` where only one stage uses a keyword, and `_local` where a material sets it.
- Turn on *Strict shader variant matching* in development builds: Unity otherwise takes a similar variant
  without a word.
- Count the variants in the build log after adding a keyword.

## Drawing many things

- `Graphics.RenderMeshInstanced` for what appears often, with arrays kept from frame to frame. A call takes
  [511 at most](https://docs.unity3d.com/ScriptReference/Graphics.RenderMeshInstanced.html), or 1023 with
  `assumeuniformscaling`; 256 is a safe size.
- `Graphics.RenderMesh` draws into every camera rendered in that frame. Call it once a frame, or things show
  up twice in a picture taken by a second camera.
- A `CommandBuffer` with `SetRenderTarget(…, DontCare, Store, …, DontCare, DontCare)` draws a
  [reflection](shaders.md#reflections-fog-and-other-passes) without a second camera.
- `new Material` in a scene that is loaded again and again leaks unless it is destroyed. Count the materials
  after some dozens of levels.
- A picture of a model that is drawn once, such as a portrait, needs no MSAA or depth target after that.
  Copy it out and release them.
