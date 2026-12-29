using GooglePlayGames;
using GooglePlayGames.BasicApi;
using UnityEngine;

public class SignIn : MonoBehaviour
{
    void Start() => PlayGamesPlatform.Instance.Authenticate(status => Debug.Log(status));
}
