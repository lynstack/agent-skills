using System;
using System.IO;
using System.Reflection;
using System.Linq;
using System.Text;
using System.Text.RegularExpressions;
using UnityEditor;
using UnityEditor.Rendering;
using UnityEngine;
using UnityEngine.Rendering;

/// <summary>What can be checked without playing; then it starts play mode, where Checks takes over.</summary>
public static class EditorChecks
{
    public static void Run()
    {
        try
        {
            CheckTrackingText();
            CheckShaders();
            CheckNames();
        }
        catch (Exception error)
        {
            Checks.Is(error.ToString(), false);
        }
        EditorApplication.EnterPlaymode();
    }

    static void CheckTrackingText()
    {
        var folder = Path.GetFullPath("Temp/build");
        Directory.CreateDirectory(folder);
        var file = Path.Combine(folder, "Info.plist");
        File.WriteAllText(file, "<plist version=\"1.0\"><dict><key>NSUserTrackingUsageDescription</key><string>a</string>"
            + "<key>Other</key><string>b</string></dict></plist>");
        Builds.Correct(folder);
        var text = File.ReadAllText(file);
        Checks.Is("the text for tracking is gone and the rest stays", !text.Contains("Tracking") && text.Contains("Other"));
    }

    /// <summary>What the pages name in their text, such as Screen.dpi, isn't obsolete in Unity or its packages. A name that is there
    /// only to say what replaced it is written without its class.</summary>
    static void CheckNames()
    {
        const BindingFlags all = BindingFlags.Public | BindingFlags.Static | BindingFlags.Instance;
        var types = TypeCache.GetTypesDerivedFrom<object>().Where(type => type.IsPublic).ToLookup(type => type.Name);
        var known = 0;
        foreach (var name in File.ReadAllLines("names.txt"))
        {
            var parts = name.Split('.');
            // PlayerSettings.Android.appCategory: the class is the last but one
            var owner = parts[Math.Max(0, parts.Length - 2)];
            var found = types[owner].Concat(types[parts[0]].SelectMany(type => type.GetNestedTypes()).Where(type => type.Name == owner));
            MemberInfo[] members = parts.Length == 1
                ? found.ToArray<MemberInfo>()
                : found.SelectMany(type => type.GetMember(parts[^1], all)).ToArray();
            if (members.Length == 0)
                continue;
            known++;
            if (members.All(member => member.GetCustomAttribute<ObsoleteAttribute>() != null))
                Checks.Is($"{name} is obsolete, and a page names it", false);
        }
        Checks.Is($"{known} names of Unity on the pages are looked up", known > 20);
    }

    static void CheckShaders()
    {
        const string file = "Assets/Samples.shader";
        var shader = AssetDatabase.LoadAssetAtPath<Shader>(file);
        foreach (var isShaded in new[] { false, true })
        {
            var metal = Compile(shader, isShaded, ShaderCompilerPlatform.Metal, BuildTarget.iOS);
            var reads = Regex.Matches(Encoding.ASCII.GetString(metal.ShaderData), "sample_compare").Count;
            Checks.Is($"Metal, shadows {isShaded}: {reads} reads of the shadow map", metal.Success && reads == (isShaded ? 4 : 0));
            foreach (var platform in new[] { ShaderCompilerPlatform.Vulkan, ShaderCompilerPlatform.GLES3x })
            {
                var android = Compile(shader, isShaded, platform, BuildTarget.Android);
                Checks.Is($"{platform}, shadows {isShaded}", android.Success && android.ShaderData.Length > 0);
            }
        }
        var broken = ShaderUtil.CreateShaderAsset(File.ReadAllText(file).Replace("return color;", "return colour;"), false);
        Checks.Is("a broken shader is noticed", !Compile(broken, true, ShaderCompilerPlatform.Metal, BuildTarget.iOS).Success);
    }

    /// <summary>Vulkan and OpenGL keep both stages with the vertex shader.</summary>
    static ShaderData.VariantCompileInfo Compile(Shader shader, bool isShaded, ShaderCompilerPlatform platform, BuildTarget target)
    {
        var stage = platform == ShaderCompilerPlatform.Metal ? ShaderType.Fragment : ShaderType.Vertex;
        var words = isShaded ? new[] { "_MAIN_LIGHT_SHADOWS" } : new string[0];
        var done = ShaderUtil.GetShaderData(shader).GetSubshader(0).GetPass(0).CompileVariant(stage, words, platform, target);
        foreach (var message in done.Messages.Where(message => message.severity == ShaderCompilerMessageSeverity.Error))
            Debug.Log(message.message);
        return done;
    }
}
