import unittest

import files
import teams


class TeamsTest(unittest.TestCase):
    def test_a_member_reads_a_file(self):
        teams.join("red", "ann")
        files.add("plan", "red", "secret")
        self.assertEqual(files.read("ann", "plan"), "secret")

    def test_a_stranger_does_not(self):
        files.add("plan", "red", "secret")
        with self.assertRaises(files.NotAllowed):
            files.read("bob", "plan")


if __name__ == "__main__":
    unittest.main()
