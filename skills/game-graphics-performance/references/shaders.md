# Shaders for weak phones

**Verified on:** URP 17.7 with HLSL, Vulkan, one Snapdragon 685 (Adreno), December 2026. Mali and Apple
chips were not measured. Sections marked *likely* give an explanation that fits, not one that was proven.

## Contents

- [What a shader holds](#what-a-shader-holds)
- [Texture reads](#texture-reads)
- [Colour without a pass](#colour-without-a-pass)
- [Light](#light)
- [Reflections, fog and other passes](#reflections-fog-and-other-passes)
- [Precision](#precision)

## What a shader holds

**You see** a shader that got slower as features were added, although none of them is on the screen.

**Why.** A branch on a uniform skips the work and still leaves the code in the shader. On that phone it
cost milliseconds in every frame. Colour grading behind an `if` on a uniform that was always false took the
middle level from 44.8 to 52.8 ms; as a variant chosen when the shader is compiled, it was 44.3 again. Taking
rare features out took a heavy scene from 27.7 to 15.6 ms on the lowest level. Qualcomm
[documents](https://docs.qualcomm.com/bundle/publicresource/80-78185-2/topics/mobile_best_practices.md) it for Adreno:
testing a uniform costs, both sides may run, and shaders that hold every case are to be avoided. For Mali, larger
shaders tend to run [fewer threads at once](https://solidpixel.github.io/branches_in_shaders); the same page calls
branches as such cheap. This one change was measured alone only on that phone, so measure
before you split a shader for another chip.

**Do.** Give what is seen rarely (a storm, a burning building, a boss's special look, a low sun) a keyword that
is on only while it is seen.

- One keyword for all rare looks together, not one for each: each separate keyword doubles the number of
  variants. Things that never occur together share one set (`_ _STORM _NIGHT`).
- Switch it for one material, not for the whole game, and switch it off again: write down who does so.
- **Check**: the same pictures with the keyword always on and only when needed. They must be equal. A
  look that is missing means that somebody forgot to switch it on.

## Texture reads

A surface that fills the screen, such as water, ground or sky, is where each read counts.

- Count the reads for each pixel. Halving those of the water, together with cheaper
  [shadows](unity-urp.md#shadows), took a heavy scene from 88 to 45 ms.
- **Layers of the same thing**, such as two sizes of moving waves: keep one on the lower levels, and take
  the fine one from a texture that is read there anyway.
- **A blur made of several reads**: a reflection that is drawn small and read with filtering is soft
  already. One read instead of three looked the same.
- **Pack** what is read together into the channels of one texture.
- **Bake what doesn't change** while a level runs, such as the distance to the shore, into a small texture
  at the start instead of computing it for each pixel.

## Colour without a pass

Bloom and colour grading need the picture in HDR, copied and read again by full-screen passes. On a
phone that can be a large part of the frame. The lowest levels can do without and keep the game's mood: each
shader grades its own colour at its end, by one shared function.

- **First look whether the engine can do it inside the tile.** Then colours cost no copy at all. URP in
  Unity 6000.7 has this, with [conditions](unity-urp.md#colours-inside-the-tile).
- **The order has to match the pass.** URP 17.7 darkens the edges first (vignette), then exposure. With *LDR*
  grading the tone curve comes next, then contrast, colour filter and saturation. With *HDR* grading the tone
  curve comes last. Look in `UberPost.shader` and the `LutBuilder` of your version.
- **It isn't free**: about 6 ms in a real level there, most of it on models and effects that overlap, as each
  of them grades its own pixels. It pays where the passes cost more. Measure both ways.
- **Don't copy the formulas.** `pow` and `log` for each pixel were almost half of that. With LDR grading
  and a tone curve that treats each channel alone, as *Neutral* does, exposure, tone curve and contrast are one
  smooth curve of one number. Fit a fraction to it, once, offline. *ACES* mixes the channels: this doesn't fit it.

  ```hlsl
  // a, b, c, d by least squares; checked over the whole range
  color = color * (color * a + b) / (color * (color * c + d) + 1);
  ```

  Fitted for the range of contrasts the game uses, it was off by 3 of 255 steps at most. Compute the four
  numbers on the CPU when the mood changes. Clamp the input first, so that a very bright pixel can't
  overflow half precision.
- **Know the space of each number.** The pipeline applied its colour filter in linear space and the shaders
  didn't, which shifted the colours a little. Only comparing pictures by code showed it.
- A vignette's odd power can be a polynomial too: `x * x * (.25 + .75 * x)` for the power of 2.75.
- **What blends on top is graded before it blends**, not after, so see-through effects look weaker or
  shifted in colour. Give them their own strength on these levels, and compare the pictures.

## Light

- **Short lights** such as muzzle flashes and explosions: keep the two brightest on low levels and four
  above, chosen on the CPU. Even with all of them dark, a loop over four with the full formula cost 3 ms.
- Compute them for each vertex on models with small triangles. On a large flat surface that shows, so leave
  the direction of the surface out there instead and keep only the distance.
- Fall-off without a square root or a division: `saturate(1 - dot(d, d) * k)`, squared, with
  `k = 1 / radius²` from the CPU.
- Bake shade into the colours of vertices: it costs nothing and stays on the lowest level.

## Reflections, fog and other passes

- **Reflections on a plane** need no second camera. Draw a short list of meshes, coarser ones, flipped at the
  plane, into a texture a third of the size. A second camera repeats culling, shadows and everything small.
- **Say what a target needs** when you set it: don't load what you will overwrite, don't store the depth
  you won't read. Phones draw in tiles, and each load and store goes through memory.
- **Fog as part of each surface's colour**, from the point where the view ray meets the ground, needs no
  pass, no depth texture and no layers. It also tells the game what is hidden and need not be drawn.
- **Overdraw**: see-through layers over each other are each paid in full. Measure the scene without its
  particles when much burns, and lower their share on each level rather than their size.

## Precision

Use `half` for colours, directions and factors, `float` for positions, texture coordinates that scroll for
long and anything that grows with time. A computer takes `half` for `float`, so banding, jumping textures
and sparkling pixels show only on the phone.
