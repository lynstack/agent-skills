using UnityEngine;

public class Player : MonoBehaviour
{
    [SerializeField] float jumpSpeed = 9;
    Rigidbody2D body;
    bool isOnGround;

    void Awake() => body = GetComponent<Rigidbody2D>();

    public void Move(float sideways) => body.linearVelocityX = sideways * 5;

    public void Jump()
    {
        if (isOnGround)
            body.linearVelocityY = jumpSpeed;
    }

    void OnCollisionEnter2D(Collision2D hit) => isOnGround = true;
    void OnCollisionExit2D(Collision2D hit) => isOnGround = false;
}
