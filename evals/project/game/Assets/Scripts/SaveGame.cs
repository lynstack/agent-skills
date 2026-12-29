using System;
using UnityEngine;

[Serializable]
public class SaveGame
{
    public int version = 1;
    public int level;
    public int coins;
    public string[] upgrades = { };

    public static SaveGame Load() => JsonUtility.FromJson<SaveGame>(PlayerPrefs.GetString("save", "{}"));
    public void Write() => PlayerPrefs.SetString("save", JsonUtility.ToJson(this));
}
