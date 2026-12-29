# What packages do to a Unity build

**Verified on:** Unity 6000.7 with `com.google.ads.mobile` 11.8.0 and `com.gameanalytics.sdk` 8.4.0, builds for
iOS, Android and macOS, December 2026. No build changed in this way has gone through a store's checks yet.

## Contents

- [See what changed](#see-what-changed)
- [A question for tracking](#a-question-for-tracking)
- [Keep a package out of a platform](#keep-a-package-out-of-a-platform)
- [Add a library for Android](#add-a-library-for-android)

## See what changed

In the package, search for
`PostProcessBuild`, `IPostGenerateGradleAndroidProject`, `IPreprocessBuildWithReport`, `RuntimeInitializeOnLoad`
and files that end in `Dependencies.xml`.

Steps after a build run in the order of their number. Give your own a high one, such as 1000, to correct what a
package wrote.

## A question for tracking

GameAnalytics links Apple's framework for tracking and adds `NSUserTrackingUsageDescription` to `Info.plist`,
unless there is one. **In a game that never tracks, take the text out. It isn't harmless.** App Store Connect
takes it as a sign that the app asks to track, and then refuses privacy answers that say it doesn't (*reported
by developers*, [2021](https://developer.apple.com/forums/thread/678920) and
[2023](https://developer.apple.com/forums/thread/731789)). If the answers are changed to say that it tracks,
the review asks where the question is.

**Take it out before the first upload.** In both threads the developers had removed it later and stayed blocked.
Why isn't settled: some suspect that the released version counts. So look for the text in the finished
`Info.plist` before each upload.

```csharp
[PostProcessBuild(1000)]
static void RemoveTrackingText(BuildTarget target, string path)
{
    if (target != BuildTarget.iOS)
        return;
    var file = Path.Combine(path, "Info.plist");
    var list = new PlistDocument();
    list.ReadFromFile(file);
    list.root.values.Remove("NSUserTrackingUsageDescription");
    list.WriteToFile(file);
}
```

A comment in the package says that Apple requires the text while the framework is linked. Apple's own
[page](https://developer.apple.com/documentation/bundleresources/information-property-list/nsusertrackingusagedescription)
ties it to use: an app without the text crashes when it uses the framework, and the system shows the text when
the app asks for permission. So make sure that nothing asks: search your code and the packages for
`requestTrackingAuthorization`, and who calls it. *Not tried*: an upload with the
framework linked and without the text. Read the mail that App Store Connect sends after it.

## Keep a package out of a platform

A library for ads in an app without ads brings permissions, size and answers owed to the store.

- **C#**: `IFilterBuildAssemblies` drops the package's assemblies for that platform. Nothing that is built there
  may use them, so put the adapter in `#if UNITY_IOS`.
- **Native parts**: in `IPreprocessBuildWithReport`, go through `PluginImporter.GetImporters(platform)` and call
  `SetIncludeInBuildDelegate(_ => false)` on those whose path is in the package.
- **Gradle**: lines that the package has added still name its library. Take them out of the `build.gradle` files
  in `IPostGenerateGradleAndroidProject`, with a high number.
- **AdMob's package stops an Android build without an app id**, also when it is left out. Any text in that field, such
  as "none", lets it pass. Turn off its own changes to Gradle and the Android part of the External Dependency
  Manager, or they download the libraries into the project.
- **Check**: search the finished app for the vendor's name, and read the permissions in the merged manifest.

## Add a library for Android

One library with a few calls needs no package: a Java file in `Assets/Plugins/Android` and a line in the
`dependencies` of `unityLibrary/build.gradle`, added in `IPostGenerateGradleAndroidProject`. Unity keeps that file
from the last build, so look whether the line is there already, and stop the build with an error if the place
for it isn't found.
