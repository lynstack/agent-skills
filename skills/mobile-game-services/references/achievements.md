# Achievements and leaderboards

**Verified on:** GameKit in the iOS simulator, without signing in; `play-services-games-v2` 22.1.0 on one
Android phone, where signing in and an earned achievement worked with a credential for the debug key. Unity
6000.7, December 2026. A real iPhone and published entries were not tried.

Both services fit behind one interface: start, state (waiting, can sign in, signed in, off), open, report a
score, report an achievement. The saved game decides what was earned; report all of it at each start, after a
success, and when somebody signs in. A new player on the same device gets everything too, so compare the
player's id when the state changes.

## Game Center

- **Signing in**: set `authenticateHandler` once. The system calls it again after signing in, after declining
  and when the app comes back. If it hands over a page, keep it and show it when the player presses the button
  for achievements.
- **When to start**: the system may greet the player or show its own page as soon as the handler is set. Platforms
  advise to sign in at the start; some games wait until the player has something to report. Ask the
  user which they want.
- **Reporting an achievement again** that Game Center already has as complete shows its banner again, with
  `showsCompletionBanner` on. Load the known ones first and send only what is new. *(Likely:
  Apple's [page](https://developer.apple.com/documentation/gamekit/rewarding-players-with-achievements) says nothing on
  repeats, and it wasn't seen on a device.)*
- **Opening its page**: `GKAccessPoint.shared`, with one of its `trigger…` calls. `GKGameCenterViewController`, which most
  examples still show, is deprecated since iOS 26
  ([documented](https://developer.apple.com/documentation/gamekit/gkgamecenterviewcontroller)).
- An id that App Store Connect doesn't know is refused, with a line in the log and no other harm.
- The build needs GameKit and the entitlement for Game Center. In Unity, add both in a step after the build.

## Google Play Games

Documentation: [signing in](https://developer.android.com/games/pgs/android/android-signin),
[setting up](https://developer.android.com/games/pgs/console/setup).

- **It signs in by itself** when the app opens. Ask `isAuthenticated()` for the result, and call `signIn()`
  only when the player presses something. Don't build a page of your own around it.
- **Ids are made by Google**, one for each achievement. Keep a table from your own ids to Google's in the
  Android resources, and let the feature hide itself while the project's id is empty.
- **A credential for each signing key**: the debug key, the upload key, and the key with which Google signs the
  app from the store. A build signed with one that is missing doesn't sign in and gives no clear reason. That
  is the first thing to check when it works on one phone only.
- **Until it is published, only listed testers** can sign in. Others get errors that look like a wrong setup.
  Publish the consent screen of the Google Cloud project first.
- `unlock` for one that is earned already shows no second banner (*seen*).
- Reading a Java field through `AndroidJavaClass` in every frame makes garbage. Read it through
  `AndroidJNI.GetStaticIntField`, with the field's id looked up once.
