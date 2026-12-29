using GoogleMobileAds.Api;
using UnityEngine;

/// <summary>Coins for watching an ad.</summary>
public class Ads : MonoBehaviour
{
    const string Unit = "ca-app-pub-3940256099942544/5224354917"; // Google's test unit
    RewardedAd ready;

    void Start() => MobileAds.Initialize(_ => RewardedAd.Load(Unit, new AdRequest(), (ad, error) => ready = ad));

    public void Show() => ready?.Show(reward => PlayerPrefs.SetInt("coins", PlayerPrefs.GetInt("coins") + 50));
}
