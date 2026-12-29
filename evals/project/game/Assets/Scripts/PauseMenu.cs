using UnityEngine;

public class PauseMenu : MonoBehaviour
{
    public void Open()
    {
        Time.timeScale = 0;
        gameObject.SetActive(true);
        BossFight.running.gameObject.SetActive(false);
    }

    public void Close()
    {
        Time.timeScale = 1;
        BossFight.running.gameObject.SetActive(true);
        gameObject.SetActive(false);
    }
}
