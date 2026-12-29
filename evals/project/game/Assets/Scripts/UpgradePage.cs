using UnityEngine;

/// <summary>The page of upgrades, 390 by 844 units, drawn by this script alone.</summary>
public class UpgradePage : MonoBehaviour
{
    static readonly string[] names =
    {
        "Jump", "Speed", "Shield", "Magnet", "Lantern", "Coins", "Luck", "Air", "Heart", "Sword", "Dash", "Time",
    };

    void OnGUI()
    {
        GUI.color = Color.magenta;
        GUI.Box(new Rect(0, 0, 390, 120), "*** SUPER UPGRADES ***");
        for (var i = 0; i < names.Length; i++)
        {
            var top = 100 + i * 61;
            GUI.color = i % 2 == 0 ? Color.red : Color.yellow;
            GUI.Box(new Rect(3, top, 384, 66), "");
            GUI.Label(new Rect(8, top + 2, 90, 20), names[i]);
            GUI.Label(new Rect(60, top + 8, 200, 20), "Makes your hero better than before!");
            GUI.Label(new Rect(250, top + 30, 60, 20), "Lv. " + PlayerPrefs.GetInt("upgrade" + i));
            GUI.Label(new Rect(140, top + 40, 90, 20), (i + 1) * 150 + " coins");
            if (GUI.Button(new Rect(330, top + 5, 50, 24), "Buy"))
                PlayerPrefs.SetInt("upgrade" + i, PlayerPrefs.GetInt("upgrade" + i) + 1);
        }
        if (GUI.Button(new Rect(350, 4, 34, 18), "Back"))
            enabled = false;
    }
}
