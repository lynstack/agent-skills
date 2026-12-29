# Screens

**Verified on:** Unity 6000.7.1f1, pictures of a built Mac app that pretends to be other screens, one iPhone and one
Android phone. Rules of the systems were read in December 2026; the resizing of iOS 27 wasn't tried.

## Units

- Measure everything in **units of the interface**, with one factor to pixels that follows the real size of the screen.
  A phone shows fewer units than a tablet, and so everything is larger on it. One game uses 480 units of height on a
  phone and 720 on a tablet or a computer.
- Decide by the **shorter side in points**, not by the name of the device: about `pixels * 160 / Screen.dpi`. Below 600 it
  is a phone, which is also where Android draws the line. `Screen.dpi` is 0 where unknown, and on Android only a rough step ([documented](https://docs.unity3d.com/ScriptReference/Screen-dpi.html)), so have a value
  for that case, and don't promise millimeters.
- Limit the factor by width as well: a nearly square window otherwise leaves no room at the sides.
- Things hang on an edge, a corner or the middle. Between them is what a wider screen adds. Try 4:3, 16:9 and 21:9.
- **A TV** is seen from a sofa: as large as on a big phone, whatever its pixels say.
- **Steam Deck**: 1280 × 800; no letter under 9 pixels of height, 12 are recommended
  ([rules](https://partner.steamgames.com/doc/steamdeck/compat)).

## Safe area

- Texts and buttons stay inside `Screen.safeArea`; the picture goes to the edges. The area belongs to the *window*, and
  changes when the device is turned round, so read it again on each change of size or orientation.
- From Android 15 on, apps always draw under the cut-out, whatever *Render outside safe area* says
  ([documented](https://docs.unity3d.com/ScriptReference/Screen-safeArea.html)).
- What is dragged near the bottom edge meets the system's swipe. On iOS, *Defer system gestures* makes it wait for a
  second one.

## The size changes while the game runs

Older advice, such as fixing the orientation and asking for full screen, no longer holds everywhere:

- **iPadOS 26** deprecates `UIRequiresFullScreen`. **With the SDK of iOS 27** it no longer keeps an app from being
  resized, on iPad and iPhone; the size then changes once, when the player lets go. A launch screen becomes a
  must ([Apple, TN3192](https://developer.apple.com/documentation/technotes/tn3192-migrating-your-app-from-the-deprecated-uirequiresfullscreen-key)).
  In Unity it is *Requires Fullscreen*.
- **Android**: apps that target Android 16 are resized on large screens, and from Android 17 on they can't opt out. Games are excepted, if the
  app declares itself one: `PlayerSettings.Android.appCategory`, which replaces `androidIsGame`
  ([Android](https://developer.android.com/about/versions/16/behavior-changes-16#ignore-orientation)). Players can still
  choose to resize it.
- **A computer**: any window size, and another screen with another density.

So look each frame whether width, height, density or safe area has changed, and if so build the page again, keeping
what was chosen, typed and scrolled. A game that is only played sideways shows a friendly page while the window is
upright, and pauses.

## Pictures of screens you don't own

Let the layout read its size from one place that a check can fill: pixels, height in points, safe area. Then one
built app takes pictures of a small phone, a phone with a notch, a tablet and a wide window, in each language, with
the controls mirrored and at their largest. Looking at these found more than any measuring.
