# Quality levels, and choosing one by itself

**Verified on:** Unity 6000.7 and URP 17.7. The automatic choice was checked with simulated devices, and
the levels were measured on one phone with a Snapdragon 685; December 2026.

## Contents

- [The levels](#the-levels)
- [A light form](#a-light-form)
- [What the player chose](#what-the-player-chose)
- [An automatic choice](#an-automatic-choice)
- [Heat](#heat)
- [Test it without devices](#test-it-without-devices)

## The levels

One place in the code holds a table of what each level turns on, and only that place sets the frame rate,
the vertical sync, the resolution and the pipeline. Everything that draws reads the table and listens for
its changes. A level never changes the rules of the game.

A starting point that held on a 3D game on phones. The numbers are to be measured, not copied:

| | High (phone) | Middle | Lowest |
| --- | --- | --- | --- |
| Pixels of the 3D view, at most | 2.2 million | 1.3 million | 0.8 million |
| MSAA | 4 | 2 | none |
| HDR, bloom, colours as passes | yes | yes, smaller bloom | no, colours in the shaders |
| Shadow map | 2048, soft | 1024, 4 reads | none, dark spots instead |
| Reflections, share of the size | 0.4 | 0.33 | none, or only what informs |
| Particles | all | 65 % | 40 % |
| Models in view / in shadows and reflections | fine / coarse | fine / coarse | coarse / coarse |
| Large surfaces | full shader | half of the reads | the simplest |

MSAA may cost less than you think: [try 2 samples](chips.md#antialiasing) on the lowest level too.

A computer takes a High of its own, with more pixels and larger maps. **A menu or a quiet scene on the
lowest level** can use better settings than a fight does, since little else runs there. Change them only
while the screen is covered.

Don't lower a level for everybody because one phone is weak. That is what the next section is for.

## A light form

Between two levels there is often a gap: the middle one is too slow for a phone, the lowest is plainer
than it needs to be. Fewer pixels alone don't close it. Give the upper levels a light form that keeps what
makes them look like themselves and drops what is seen least: the passes for bloom and colours, triangles on
land, some pixels. On that phone the light form took two thirds of the time of the full one, 21 instead
of 31 ms, and 15 with fewer pixels.

## What the player chose

- Keep it. A phone that is too slow for it draws the same level with fewer pixels, then in its light form,
  and never slips to another level without a word.
- Say in the settings what a level needs ("for strong phones"), and offer *Auto* as the default.
- Remember the settled step for each choice, so that the next start doesn't stutter its way down again.

## An automatic choice

Make a list of steps from the best to the cheapest, each a level, a form and a share of the resolution, and
go through it by frame times. The simple version (late frames: down, smooth: up) fails in ways that players
notice:

| What goes wrong | What prevents it |
| --- | --- |
| It swings between two steps | A step up is a trial. If it fails, go back and wait twice as long before the next one, up to ten minutes |
| A weak phone stutters for half a minute, one step at a time | When frames take longer than 1/24 s in two windows in a row, skip to the next step that saves more than pixels |
| A moment's load from another app sends a fast phone to the lowest step for good | One bad window isn't enough. Hopeless frames need two in a row |
| The change itself causes slow frames, which cause the next change | Ignore the half second after a change, and the first window after it |
| A phone that saves its battery at 30 frames a second is sent to the lowest step and gains nothing | If the lowest step is as late as a better one was, return to the best-looking one that was about as fast, and stay for some minutes |
| A pause or a loading screen counts as a slow frame | Leave out frames longer than a quarter of a second, but not when many come in a row: that is a very slow device |
| A trial of a much too heavy step freezes the game | Give it up after half a second when frames are hopeless |
| The first use of the other level's shaders stalls in the middle of a fight | Draw one frame at each level it may take while the screen is covered |

Values that worked: windows of 90 frames, or 1.5 s if that is shorter; a frame is late above 1.35 times the
wanted time; down when over 30 % are late twice in a row, or over 80 % once, unless they are
hopeless, which takes two; up after 30 s with less than
5 % late. Start phones on the middle level.

Each step you add between the others makes the weakest phones wait longer until they reach theirs. Check that
time again after adding one.

## Heat

Frame times tell of heat only once the phone has slowed down, and then it takes much less work to cool it again.
Android can [warn earlier](https://developer.android.com/games/optimize/adpf/thermal) (*documented, not tried
here*):

- Ask `getThermalHeadroom` at most every 10 seconds, or it answers NaN. NaN or 0 the first time means that the phone
  can't tell.
- Google's rule of thumb: from 0.85 do less if you can, from 0.95 at once, and above 1.0 stay low until the value
  falls.
- **Go down early and in small steps**, resolution first, then the frame rate. Don't try a step up while the
  value is high, however smooth the frames are.
- Unity's Adaptive Performance package offers the same as a warning level, on the phones it supports.

## Test it without devices

Keep the choice apart from the engine: a class that takes a frame time and returns a step. Then feed it
simulated devices for 15 minutes each, with some noise and an odd hitch, and check on which step it ends,
how soon, and how often it changed:

- a fast phone, which must stay at the top; a weak one, which must settle in the middle of the list;
- one too weak for every step, and one that takes 300 ms for a frame;
- a fast phone that is busy for a second and a half after a minute, and one that stops for a moment at
  each change: both must end where they would have without it;
- one that holds itself to 30 frames a second; one that becomes twice as slow after two minutes, from heat;
- a strong device that starts on a low step, which must climb.

Use times measured on a real phone for at least one of them. Then watch it once on a real phone, since a
simulated one doesn't stall when shaders change.
