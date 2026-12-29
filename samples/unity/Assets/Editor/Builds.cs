using System.IO;
using UnityEditor;
using UnityEditor.Callbacks;
using UnityEditor.iOS.Xcode;

/// <summary>The samples about builds.</summary>
public static class Builds
{
    public static void Correct(string path) => RemoveTrackingText(BuildTarget.iOS, path);

//@ mobile-game-services/references/unity-builds.md csharp
}
