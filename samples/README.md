# The code in the skills, compiled and run

```bash
python3 scripts/check_samples.py
```

takes every code sample out of the pages of the skills as it stands there, compiles it in the project in
[unity](unity) or against Apple's SDK, and runs what can run without a device. Calling something obsolete or
deprecated is an error. It needs a Mac with Xcode and the version of Unity in
[ProjectVersion.txt](unity/ProjectSettings/ProjectVersion.txt); the first run takes some minutes, as Unity
imports the packages, later ones about a minute. What it
makes is in `samples/build`, about 1 GB, not in Git: delete it when you are done.

- A line `//@ <page> <language>` in a file here stands for all samples of that language on that page. A page with a
  sample that no file here asks for fails `scripts/check.py`.
- What a sample does is checked in `unity/Assets/Checks.cs` (in play mode) and `unity/Assets/Editor/EditorChecks.cs`.
- It proves the code against the versions named here, with virtual devices. It says nothing about a real
  gamepad, a phone or a store.
- With a new version of Unity or of a package: change it here, run it, correct the page, then its
  `**Verified on:**`.
