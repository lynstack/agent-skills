# AdMob, ads with a reward

**Verified on:** `com.google.ads.mobile` 11.8.0 from OpenUPM, Unity 6000.7, on iOS with Google's ads for
tests; documentation read in December 2026. Real ads, ads on Android and the consent form in Europe were not
tried.

Documentation: [rewarded ads](https://developers.google.com/admob/unity/rewarded),
[test ads](https://developers.google.com/admob/unity/test-ads),
[consent](https://developers.google.com/admob/unity/privacy).

## Never your own ads

Development builds use Google's unit for tests, always: rewarded is
`ca-app-pub-3940256099942544/1712485313` on iOS and `ca-app-pub-3940256099942544/5224354917` on Android. Google
may flag an account whose owner presses real ads. To try a build with real units, register the phone as a test
device first; that can take from minutes to a day.

## Loading

- An ad is good for an hour after loading. Drop it after 55 minutes, **by the wall clock**: the engine's
  time stands still while the phone sleeps.
- Each ad shows once. Load the next one after it was closed or failed, not while it runs.
- Don't load again straight from the callback of a failure. Wait 15 seconds, then twice as long each
  time, up to ten minutes.
- "Is an ad ready" is asked often, so it must be cheap, and a button for an ad that isn't there must not be
  shown.
- Callbacks come on another thread. Pass them on with `MobileAdsEventExecutor.ExecuteInUpdate`, or through the
  game's `SynchronizationContext`. Either waits while the app is paused. The old switch
  `RaiseAdEventsOnUnityMainThread` is obsolete since 10.7.0, and gone in the version after 11.8.0, which also
  fetches the iOS part by Swift Package Manager only
  ([changelog](https://github.com/googleads/googleads-mobile-unity/blob/main/ChangeLog.txt), December 2026).

## The reward

- **The reward can arrive after the ad was closed.** Note it when it comes, and decide a frame or two after
  the end.
- End once only: closing, failing and your own time limit can each arrive, in any order.
- An ad that hasn't appeared after six seconds must be left by the player. If its reward still arrives, pay
  it.
- Keep the game silent and paused under the ad, and tell the SDK when the player has turned sound off.
- How long an ad runs and when it can be closed is decided by Google and the advertiser. There is no setting
  for it.

## Consent

1. `ConsentInformation.Update` at every start, before anything else. Without it, `CanRequestAds()` is false.
2. If `CanRequestAds()`, initialize and load. If a form is available, load it and show it where an ad could
   first be offered, never in the middle of play. Then ask again.
3. Where `PrivacyOptionsRequirementStatus` is `Required`, the settings need a button that opens the form again.
4. The form for Europe has to be made in AdMob's console, under *Privacy & messaging*.
5. To see it elsewhere, use `DebugGeography.EEA` with the device's hashed id. `Reset()` is for tests only.

An account that isn't approved yet gets `NotRequired` everywhere, which looks like a mistake in the code.

## Without tracking

If the game doesn't ask for permission to track, say the same to the ads: in `RequestConfiguration`,
`PublisherPrivacyPersonalizationState.Disabled` and `PublisherFirstPartyIdEnabled = false`, before
`Initialize`. That may lower the income: a decision for the user.

## Before a release

`app-ads.txt` at the root of the site that the store names for the developer; a page below the root doesn't
count. The app linked to its page in the store. `MaxAdContentRating` set to fit the age rating of the game. On how to
keep the package out of a platform without ads: [unity-builds.md](unity-builds.md#keep-a-package-out-of-a-platform).
