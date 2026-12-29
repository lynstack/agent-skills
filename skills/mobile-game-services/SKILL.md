---
name: mobile-game-services
description: Add, update, fix or remove outside services in a mobile game - analytics, ads, consent, achievements, leaderboards, the prompt for a rating. Use this when events, ads, sign-in or the rating card don't show up, for everybody or only in some countries, accounts or phones, when an SDK still sends after a player said no, when deciding whom to ask for consent, and when filling in the privacy label or Data safety for a store. Covers GameAnalytics, AdMob, Game Center, Google Play Games and in-app review, in Unity for iOS and Android. Not for choosing which events or rewards a game should have, and not for a game's own server.
license: MIT
---

# Services in a mobile game

**Verified on:** Unity 6000.7; the versions of each SDK are in its file. Documentation read in December
2026. Most was tried in the iOS simulator and on one Android phone, and not yet through a release in a
store: each file says what nobody has tried.

**Versions move.** If the project has a newer version of something than the page names, read the changelog in
between before you use what the page says. What is deprecated by then, or has a named successor, is out: use the
successor, if the oldest version the project supports has it, and tell the user that the page is behind. In a project
with an older version, check first that what the page names exists there.

An SDK is a program of somebody else's inside the game. It starts by itself, changes the build, calls home
and waits for things that exist only after a release. Most trouble comes from what it does unasked, so look at
that first.

| Service | Read |
| --- | --- |
| Counting what players do, with GameAnalytics | [references/gameanalytics.md](references/gameanalytics.md) |
| Ads that players choose to watch, and Google's consent form | [references/admob.md](references/admob.md) |
| Achievements and leaderboards: Game Center, Google Play Games | [references/achievements.md](references/achievements.md) |
| The store's card for a rating | [references/store-review.md](references/store-review.md) |
| Whatever a package adds to the build, and how to keep it out | [references/unity-builds.md](references/unity-builds.md) |

For another vendor, the steps below hold; read its own documentation for the rest.

## 1. Keep the vendor in one place

- The game calls an interface of its own ("a stage was lost", "is an ad ready"). One folder knows the SDK,
  and one function there chooses an adapter for the platform, or none. Then a platform without the
  SDK works, and a change of vendor touches one file.
- Where there is none, a development build has a stand-in that writes each call to the log. It makes the
  game's side testable without a phone, an account or a network.
- Automated runs never make an adapter: they would be counted as players.
- **Development builds report to an account, a game or an ad unit for tests**, chosen by the same switch that
  makes the build a development build, not by hand.

## 2. Find out what it does by itself

Before you write the adapter, build once without the package and once with it, and compare the
generated Xcode and Gradle projects: `Info.plist`, entitlements, frameworks, `AndroidManifest.xml`,
permissions, libraries. Then search the package's source for its build steps, its initialization at the start
and its observers of the app's life. For each thing you find, decide: keep, configure or
[take out](references/unity-builds.md).

## 3. Ask before the first call

This is about how to build what the law and the stores ask, not legal advice: tell the user what you
assumed.

- **Before a yes, don't start the SDK at all.** A switch that turns events off is not silence. One SDK went on
  fetching its settings from its server with events off, each time the app came back to the front.
  The one exception is an SDK that asks for consent, such as Google's for ads: it has to call its server first.
- **Two questions?** A vendor's form for ads doesn't cover your analytics unless you set it up to. Decide with the
  user which comes first, and never show both at once.
- **Where consent is needed**: at least the European Economic Area, the United Kingdom and Switzerland. Take
  the country of the device's settings *and* its time zone, and ask if either points there or neither is
  known. On Android the country belongs to the language: a phone in Berlin set to English (United States) says
  US.
- Ask at a quiet moment, not before the first play. Both answers are equally easy to press, and the
  settings have a place to change the answer.
- After a no: stop, delete the id you made, and don't ask at each start.
- **Never track by accident.** If the game doesn't ask for permission to track, turn the advertising id
  off in *each* SDK, before it starts and at every start.

## 4. Write the adapter for a bad day

- **Callbacks** come on other threads, late, twice or never. Bring them to the game's thread, let the first
  one count, and give the player a way out after some seconds.
- **No network**: retry with growing pauses, not at once. Know whether the SDK keeps events for later.
- **Report a state, not only an event.** Work out achievements and scores from the saved game and report them
  all once at each start. What was lost on a train arrives later, and a player who signs in after a month gets
  what they earned.
- **Ids are for good.** They stand in a console, in reports and in saves: never rename them, never
  translate them, and send no text that a player wrote.
- **Lists that must match**: many consoles drop a value that wasn't declared, without an error. Keep the
  list in the code beside its use, and check that nothing else is ever sent.

## 5. Look at what leaves the device

A build that compiles and a line in your own log prove little. In a development build, on a device:

1. each kind of event arrives in the vendor's console, in the game for tests;
2. before the answer about consent, the log and the network show nothing of the SDK, except of one that asks for it;
3. after a no, still nothing: also after leaving the app and coming back, and after a restart;
4. after a second yes, it counts again;
5. in flight mode the game plays on, and what is kept arrives later;
6. the build for players holds the real keys, and none of the ones for tests.

After every update of an SDK, do 2, 3 and step 2 above again.

## 6. What works only once it is published

Tell the user early, as these take days and only they can do them:

| Service | Until then |
| --- | --- |
| Game Center entries, added to the version that is reviewed | reports are refused with a line in the log |
| Play Games: a credential for each signing key, then published | only listed testers can sign in |
| Google's rating card | seen only in an app installed from a track in Google Play |
| AdMob: the app linked to its store page and reviewed, `app-ads.txt` on the developer's site | few ads or none |
| Consent form for Europe in AdMob's console | no ads there |

**The stores ask what the app collects, SDKs included** (*documented*:
[Apple](https://developer.apple.com/app-store/user-privacy-and-data-use/),
[Google](https://support.google.com/googleplay/android-developer/answer/10787469)). Start from the
`PrivacyInfo.xcprivacy` in each SDK, then correct it for what you turned off. The privacy policy has to be
online before the version that collects. Publishing, sending answers to a store and accepting a vendor's
terms are for the user to do or to approve.

## Report

What the SDK does by itself and what you did about it; what was seen arriving, on which device; what
wasn't tried; and the list of what the user has to do in which console.
