---
name: multi-platform-game
description: Make one game work well on phones, tablets, computers, handhelds and TVs, with touch, mouse and keys, and gamepads. Use this when porting a game or adding a platform, when adding or fixing gamepad or controller support, button prompts, menu navigation without a pointer or changeable buttons, when a layout breaks on a tablet, a notch, a wide or resized window, when a build fails for only one platform, when choosing or raising the minimum OS version, chip or memory, and for what differs in the app's life, such as pause, the back button and vibration. Details are for Unity 6 with the Input System, on iOS, Android, Mac and Steam Deck. Not for frame rate, not for ads or achievements, and not for deciding what a screen should say.
license: MIT
---

# One game on many platforms

**Verified on:** Unity 6000.7.1f1 with Input System 6.7.0, builds for iOS, Android and macOS; documentation read
in December 2026. Real devices were few: one iPhone, one budget Android phone, one Mac, one Joy-Con. The other
gamepads were tried by the words with which each system announces them, and with virtual ones.

**Versions move.** If the project has a newer version of something than the page names, read the changelog in
between before you use what the page says. What is deprecated by then, or has a named successor, is out: use the
successor, if the oldest version the project supports has it, and tell the user that the page is behind. In a project
with an older version, check first that what the page names exists there.

What goes wrong on the second platform was mostly decided on the first: a check for the platform in fifty places,
a page that only a finger can use, a size in pixels. So settle these before the second one is added.

## 1. Write down what has to work

One line for each platform the game is meant for: its inputs, the smallest and the widest screen, how far away the
eyes are, what it lacks (a pointer, vibration, a quit button, a second stick), and who can try it on a real one.
Ask the user for what you can't tell. Consoles have rules that only licensed developers may read: say so, and don't
guess them.

Add the **oldest system and the weakest device**. The engine's minimum says that the game starts there, not that it can be
played. On the App Store a required chip can't be added after the first release, so this is settled before it.
[references/requirements.md](references/requirements.md) has how to choose, what each store allows, and how to read it in a
finished build.

## 2. Keep the differences in one place

- One class answers questions about the device: size in points, safe area, starts with touch, can vibrate. The
  rest of the game asks for the **ability**, never for the platform.
- What only one system has (its achievements, its card for a rating) sits behind an interface, with a stand-in
  that writes to the log.
- **Code inside `#if` is compiled for that platform alone.** The editor and the other builds don't see its
  mistakes. After a change there, compile for that platform, also without your developer's tools. It is just as easy
  the other way round: a check that names a class which exists only on computers stopped all builds for phones.
- Rules, saves and random numbers don't know the platform. A save made on one loads on any other.

## 3. Let every input do everything

- Name **actions** (fire, confirm, pause), and give each a touch, a key and a button of its own that suits the
  hand. No part of the game reads a button directly.
- **Follow what the player used last**, at any moment: a tablet has a keyboard, a computer a gamepad. Prompts,
  pointer and touch controls change with it. Ignore what nobody did on purpose: a stick that drifts, a mouse nudged
  by a few pixels while a stick is held.
- Every page can be used with a gamepad alone, and with keys alone, from the first start to the credits.
- Players can change buttons, and can't lock themselves out.

[references/gamepads.md](references/gamepads.md) has the families and their signs, the moving frame for menus, changing
buttons, gamepads that Unity gets wrong, and tests without hardware. Read it before you write any of this.

## 4. Lay out for sizes, not for devices

Measure in units that follow the real size, hang everything on an edge or the middle, stay inside the safe area,
and lay out again whenever the window changes. **Fixed full screen is going away**: built with the SDK of iOS 27, an app
is resized even if it asks not to be. Android spares apps that are declared as games, but players may choose otherwise. [references/screens.md](references/screens.md) has the numbers, the rules
of the systems, and how to take pictures of screens you don't own.

## 5. Expect to be interrupted

[references/app-life.md](references/app-life.md) has pause and focus, the back button, vibration and store rules. In
short: save when the app is left, as no further frame may come; pause when a gamepad in use is lost; a lost focus
isn't always a player who left.

## 6. Try it

1. Each build compiles, for players and for developers.
2. Pictures of every page on the smallest phone, a phone with a notch, a tablet, a wide window and a TV size, in the
   longest language. Look at them.
3. A test goes over every page by gamepad and lists the buttons that no direction leads to.
4. A test announces each gamepad in the words of each system and looks what the game takes it for.
5. On a real device: how it feels, vibration, the back button, a call in the middle of play, a gamepad that is
   switched off. No emulator shows these.

## Report

Say for each platform what was built, what was looked at in pictures, and what was tried on a real device. The
three are different things. Name what nobody has tried.
