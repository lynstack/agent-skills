import unittest

import invites
import sessions


class RoomsTest(unittest.TestCase):
    def test_a_session_has_its_user(self):
        self.assertEqual(sessions.user_of(sessions.sign_in("ann")), "ann")

    def test_an_invite_lets_people_in(self):
        code = invites.invite("red")
        invites.join(code, "ann")
        invites.join(code, "bob")
        self.assertEqual(invites.rooms["red"], {"ann", "bob"})

    def test_an_unknown_code_is_refused(self):
        with self.assertRaises(invites.NotInvited):
            invites.join("none", "ann")


if __name__ == "__main__":
    unittest.main()
