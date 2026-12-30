# The profile of a game

What to look for in a game, by entry. Take only what you find in this one.

- **Checks**: what runs without the engine (rules, data, levels), as it is fast and CI can run it, and what needs
  the engine from the command line. Name the version of the engine, how long a run takes, and where it says what
  failed: engines can write errors only to a log. What compiles for one platform alone needs a build for it.
  In CI, an engine may need a license or isn't there at all: say what is run by hand.
- **Ask first**: the save format, prices and rewards, the age rating, a new package for the engine, assets from
  outside and their licenses, an upload to a store.
- **Never**: rename what saves, levels or balance files hold by name; edit what a script or the engine generates.
- **Risky changes**: saving and loading, the step of the simulation and its random numbers, purchases and ads, whatever
  is drawn in each frame, build settings.
- **Cases**: each platform with its inputs, the smallest and the widest screen, the weakest device, languages, levels of
  quality; a new save, a finished one, a damaged one and one from the last release; pause, retry, leaving in the
  middle, losing the connection.
- **Shared mechanisms**: random numbers, time (a pause must stop it), input, text and its translations, sounds, tunable
  numbers, pooling.
- **Tests**: rules apart from the engine, if they are; a bot or a replay with a fixed seed; what only a person can judge.
- **Reproducing**: seed, level and save that lead there; a debug menu; logs of a device.
- **Seeing it**: the built game, not only the editor. A command that takes pictures of set scenes, and a switch to run
  without sound.

**What the game is meant to be** (players, pillars, targets) belongs in its design documents, not here.

## By engine

- **Unity**: one editor at a time has a project open, so a run from the command line fails while the editor is open. A
  `.meta` file belongs to its asset: it is committed, moved and deleted with it, or references break. The `.csproj` files
  are written by the editor and usually not in Git; `dotnet format whitespace <folder> --folder --verify-no-changes`
  checks the format without them, by `.editorconfig`.
- **Godot, Unreal, another engine or your own**: find in the project how it runs without a window, how it imports
  assets in a fresh clone, which files the engine writes, and which of them are committed. Look up the command in the
  documentation of the version the project uses.
- **No engine** (a browser, a library, a terminal): treat it as the program it is, plus the entries above.
