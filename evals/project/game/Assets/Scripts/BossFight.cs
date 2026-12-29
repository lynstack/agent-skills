using System.Collections;
using UnityEngine;

public class BossFight : MonoBehaviour
{
    public static BossFight running;
    [SerializeField] GameObject boss;
    public int health = 20;

    IEnumerator Start()
    {
        running = this;
        while (health > 0)
        {
            yield return new WaitForSeconds(2);
            boss.GetComponent<Animator>().SetTrigger("Attack");
        }
        Destroy(boss);
    }
}
