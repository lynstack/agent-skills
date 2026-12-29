# What differs between graphics chips

**Verified on:** nothing here was measured by us. It is what the makers of the chips and a few studios
publish, read in December 2026. *Measured* means measured by the source named.

Nearly all phones draw in tiles: Adreno (Snapdragon), Mali and Immortalis, PowerVR, Apple. What is cheap
on one can be dear on another, so test on two families at least, with a weak Mali among them.

Sources: [Arm's guide](https://documentation-service.arm.com/static/67a62b17091bfc3e0a947695) (3.4) ·
[Qualcomm](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md) ·
[Imagination](https://docs.imgtec.com/performance-guides/graphics-recommendations/html/topics/z-pre-pass-and-powervr.html)
and [on MSAA](https://docs.imgtec.com/performance-guides/graphics-recommendations/html/topics/msaa-performance.html)
· [Apple, WWDC 2020](https://developer.apple.com/videos/play/wwdc2020/10632/) ·
[HypeHype, 2024](https://community.arm.com/cfs-file/__key/communityserver-blogs-components-weblogfiles/00-00-00-20-66/3225.siggraph_5F00_mmg_5F00_2024_5F00_HypeHype.pdf)
· [Samsung, 2023](https://dev.vulkan.org/user/pages/09.events/vulkanised-2023/vulkanised_2023_battle_tested_optimisations_for_mobile_v2.pdf)

## The order of drawing

1. **Opaque things**: roughly front to back. PowerVR, Apple and Mali from G725 on find the visible surface
   themselves, so sort by material there.
2. **Cut-outs** (`discard`, `clip`, alpha test, alpha to coverage) after all opaque ones. All four makers warn
   about them: they weaken or switch off the early rejection of hidden pixels. On Adreno a discarded pixel
   often still pays for its shader. Prefer real geometry, or blending for small things.
3. **See-through things** last, with anything that writes depth in the shader, uses the stencil or changes the
   depth comparison: on Adreno these can switch the early rejection off for what follows.

**No depth prepass** by habit. Arm, Imagination and Apple call it needless or harmful on their chips, and it
doubles draws and triangles. Adreno has a fast path for it: measure there.

## Antialiasing

MSAA is cheap in tiles, if the samples are resolved inside the pass and never stored. For 4 samples at 1080p
and 60 frames a second, Arm gives 3.9 GB/s when they are stored and 0.5 GB/s when they aren't.

| Chip | 2 samples | 4 samples |
| --- | --- | --- |
| Mali | cheap | cheap |
| PowerVR | almost free | noticeable |
| Adreno | practically free | measure |

So try 2 samples on the lowest level before you drop it.

## Pixels, textures and triangles

- **HDR in 32 bits** (`R11G11B10`) instead of 64, where no alpha is needed: from 53 to 60 frames a second on
  a Mali-G76 (*measured*, Samsung).
- **Textures**: ASTC, and mipmaps for all that is seen in 3D. On Mali, trilinear costs twice as much as
  bilinear, and bilinear with 2 anisotropic samples is often both faster and sharper. More samples cost more
  on every chip.
- **Tiny triangles cost pixels too**: aim for 10 to 20 pixels each (Arm). Dense models made about 60 % more
  pixel work in one engine; packing a vertex from 52 to 24 bytes saved 10 % of its GPU time (*measured*,
  HypeHype, Mali-G57).
- **Data of an instance**: read it in the vertex shader and hand over what the pixel needs. One such read per
  pixel cost 0.5 ms over the full screen (*measured*, HypeHype).
- **Half precision** is up to twice as fast. Mixing it with `float` costs conversions on Mali and PowerVR, so
  keep a whole calculation in one of them. In Metal write `0.5h`: a plain `0.5` makes the expression `float`.

## See the cost of each pass

Leaving out [one part at a time](measuring.md) ranks them. These say why:

| Chip | Tool |
| --- | --- |
| Adreno, Mali and others on Android | [Android GPU Inspector](https://developer.android.com/agi/frame-trace/renderpasses): time of each pass; on Adreno apart for sorting, drawing, loads and stores |
| Mali | Streamline, and the Mali Offline Compiler for a single shader |
| Apple | Metal System Trace for each pass, the Metal debugger for a shader |
