# GameAnalytics

**Verified on:** `com.gameanalytics.sdk` 8.4.0 from OpenUPM, Unity 6000.7, in the iOS simulator; its public
source and its documentation read in December 2026. A real iPhone, an Android phone and an upload to a store
were not tried.

Documentation: [Unity configuration](https://docs.gameanalytics.com/integrations/sdk/unity/configuration).

## Setting up in code

The SDK wants an asset with settings in `Resources/GameAnalytics`. It may stay empty: everything can be set in
the adapter, in this order. It keeps keys and lists beside the code that uses them.

```csharp
var s = GameAnalytics.SettingsGA;                      // null if the asset is missing
var platform = Application.platform;
if (!s.Platforms.Contains(platform))
    s.AddPlatform(platform);                           // adds a second one if it is there already
int at = s.Platforms.IndexOf(platform);                // not 0: the asset may list others
s.UpdateGameKey(at, key);
s.UpdateSecretKey(at, secret);
s.ResourceCurrencies = new List<string> { "coins" };
s.ResourceItemTypes = kinds;
s.CustomDimensions01 = heroes;
GameAnalytics.EnableAdvertisingIdTracking(false);      // isn't remembered: at every start, before Initialize
GameAnalytics.SetCustomId(randomId);                   // can't change after Initialize
GameAnalytics.Initialize();
```

- The keys are inside every app and can be read there: don't treat them as a secret, and don't rely on
  the numbers being safe from forgery. Still keep them out of examples and logs.
- Do this in the app only. In the editor it may write the keys into the asset, and so into git (*likely*).
- **One game in the console for each platform, and one for development builds.**

## Values that vanish without an error

- **Currencies, item types and custom dimensions** have to be listed before `Initialize`; others are
  rejected. The SDK's header allows 20 values in a list, of up to 32 characters.
- **Custom dimensions** need nothing in the console, although the page on configuration above says so: they
  are [defined in the SDK](https://docs.gameanalytics.com/event-tracking-and-integrations/advanced-tracking/custom-dimensions/),
  and the settings of a game have no place for them (*seen*). To check that they arrive, open *Realtime >
  Live events* with *Raw JSON* on and look for `custom_01` to `custom_03`.
- Currencies hold letters only.
- **An event's id** has up to 5 parts joined by `:`. The header of 8.4.0 allows 32 characters for a part, the
  documentation 64: stay within 32.
- Each day counts only so many different ids
  ([limits](https://docs.gameanalytics.com/event-tracking-and-integrations/data-retention-and-limits/event-tracking-and-cardinality-limits)): never put a number that grows, a seed or a
  player's id into an event's name. Use its value.
- Details fade after some months. Note what a version showed before they do.

## A no that isn't one

`SetEnabledEventSubmission(false, false)` stops events; the second value says that they are not even kept for
later. **On iOS the SDK still begins a session whenever the app comes back to the front, and asks its server for
settings then** (*seen* on 8.4.0). Manual sessions, which should prevent that according to the header, didn't.
On Android, `SetEnabledManualSessionHandling(true)` is the switch for it, not verified on a phone.

Before a first yes, don't call `Initialize`: then nothing is sent. For a no that comes later, take the
SDK's observer away. This uses its inner names, so it looks before it calls:

```objc
#import <UIKit/UIKit.h>

@protocol SessionObserver
+ (id)sharedInstance;
- (void)headingToForeground:(NSNotification *)notification;
@end

extern "C" void CountSessions(bool on)
{
    Class<SessionObserver> state = (Class<SessionObserver>)NSClassFromString(@"GAState");
    SEL comesBack = @selector(headingToForeground:);
    if (![(id)state respondsToSelector:@selector(sharedInstance)] || ![[state sharedInstance] respondsToSelector:comesBack])
    {
        NSLog(@"Error: GameAnalytics has changed, its sessions can't be turned off");
        return;
    }
    id<SessionObserver> observer = [state sharedInstance];
    NSNotificationCenter *center = NSNotificationCenter.defaultCenter;
    [center removeObserver:observer name:UIApplicationWillEnterForegroundNotification object:nil];
    if (on)
    {
        [center addObserver:observer selector:comesBack name:UIApplicationWillEnterForegroundNotification object:nil];
        [observer headingToForeground:nil];    // the last session may have ended in the background
    }
}
```

A simpler way, if it suits the game: apply a no by not starting the SDK from the next start on, and tell the
player so.

**Check**, and again after each update: turn on the SDK's info log, say no, leave the app, come back. The log
has no `Resuming SDK`.

## Ids and tracking

- With the advertising id off, the SDK never reads it and makes its own user id random (*documented*).
- Every event on iOS still held Apple's id for vendors, `ios_idfv`, and there was no switch for it (*seen*). On
  Android it may be the app set id. Apple
  [allows](https://developer.apple.com/app-store/user-privacy-and-data-use/) that id for analytics across one
  provider's own apps without asking; it belongs in the privacy label.
- The package links Apple's framework for tracking and writes `NSUserTrackingUsageDescription` into
  `Info.plist`, with a text about personalized ads. See [unity-builds.md](unity-builds.md#a-question-for-tracking).

## Errors

`GA_Debug.HandleLog` sends exceptions and errors from Unity's log, ten in a run at most. If you set the SDK
up in code, subscribe it to `Application.logMessageReceived` yourself, and unsubscribe it after a no.
