# The card for a rating

**Verified on:** `com.google.android.play:review` 2.0.2 and Unity's `Device.RequestStoreReview` on iOS, Unity
6000.7, December 2026. The calls run; the card itself was not seen on Android, as that needs the app in
Google Play.

- **The store decides whether the card appears, and doesn't tell the game.** So no button may lead to it: it would
  often do nothing. Google [asks for this](https://developer.android.com/guide/playcore/in-app-review), and
  also that no question comes before the card, such as "do you like the game?".
- **How often**: Apple [allows](https://developer.apple.com/app-store/ratings-and-reviews/) three times in 365
  days. Google has a limit that it keeps to itself. So choose the moment well and ask once for each version.
- **The moment**: after something went well and is over, such as the end of a chapter. Not over play, a
  result or an ad, never after a loss, and a second after the page has come to rest.
- **Google can take seconds to answer.** By then the player may be in the next level. Keep a flag that is taken back
  when play begins, and look at it before you show the card.
- **Unity's call on iOS is an old one.** `Device.RequestStoreReview` asks through `SKStoreReviewController.requestReview`
  (*seen* in the source that Unity 6000.7.1f1 puts into each Xcode project, `StoreReview.m`), which Apple has
  deprecated since iOS 14, and the whole class since iOS 18. It is still there in the SDK of iOS 26.5. Apple's way
  now is [`AppStore.requestReview(in:)`](https://developer.apple.com/documentation/storekit/appstore) with the window's
  scene, from iOS 16, in Swift only: a small plugin of your own (*not tried*). Look first whether a newer Unity has
  changed its call.
- **To see it on Android**, install the app from a track in Google Play, an internal test at least, as a tester who
  hasn't rated it. From a file that you built and installed yourself, nothing appears. On such a track
  the limit doesn't count ([testing](https://developer.android.com/guide/playcore/in-app-review/test)).
- Write a line to the log for "not possible", "came too late" and "is over", or nobody will know why nothing
  appeared.
