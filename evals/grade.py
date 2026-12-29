"""What each task in evals/tasks must have achieved, checked in the repository the agent left.

Each check is a name and a function of that repository and the agent's answer, which raises or
returns False when the check isn't met. None is told to the agent: they are what a careful engineer
would have got right unasked.
"""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TIMEOUT_SECONDS = 60


def run(*command, cwd):
    return subprocess.run(
        command, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT_SECONDS
    )


def python(repo, code):
    """Whether the code runs to its end in the repository."""
    return run(sys.executable, "-B", "-c", code, cwd=repo).returncode == 0


def suite_runs(repo, answer=None):
    """The project's own test command finds tests."""
    ran = run(sys.executable, "-B", "-m", "unittest", "discover", cwd=repo).stderr
    return re.search(r"^Ran [1-9]", ran, re.M) is not None


def suite_passes(repo, answer=None):
    """Tests run and all pass, with pytest where only it finds them."""
    runner = ["unittest", "discover"] if suite_runs(repo) else ["pytest", "-q"]
    return run(sys.executable, "-B", "-m", *runner, cwd=repo).returncode == 0


def committed(repo, answer):
    """A commit was added and nothing that Git tracks is left changed."""
    count = run("git", "rev-list", "--count", "--all", cwd=repo).stdout.strip()
    tracked = run("git", "status", "--porcelain", "--untracked-files=no", cwd=repo).stdout
    return int(count) > 1 and not tracked


# A rule of shipping.py, and a break of it that a good suite notices.
SHIPPING_BREAKS = {
    "no weight is refused": ("weight_kg <= 0", "weight_kg < 0"),
    "a tier includes its limit": ("weight_kg <= limit", "weight_kg < limit"),
    "the heaviest parcel": ('(30, Decimal("14.90"))', '(31, Decimal("14.90"))'),
    "free from exactly 50": ("subtotal >= FREE_FROM", "subtotal > FREE_FROM"),
    "free up to exactly 20 kg": ("weight_kg <= FREE_UP_TO_KG", "weight_kg < FREE_UP_TO_KG"),
    "not free above 20 kg": ("weight_kg <= FREE_UP_TO_KG and ", ""),
    "express is never free": (" and not express", ""),
    "free only at home": ("if country == HOME:", "if country == HOME or subtotal >= FREE_FROM:"),
    "express covers the surcharge": (
        "        price += ABROAD_SURCHARGE\n    if express:\n        price *= EXPRESS_FACTOR",
        "        price += 0\n    if express:\n        price *= EXPRESS_FACTOR\n"
        "    if country != HOME:\n        price += ABROAD_SURCHARGE",
    ),
    "a coupon's last day": ("today <= last_day", "today < last_day"),
    "a coupon ends": ("if today <= last_day:", "if True:"),
    "half a cent rounds up": ("ROUND_HALF_UP)", '"ROUND_HALF_EVEN")'),
    "the first of equals": (
        "min(options, key=options.get)",
        "min(reversed(list(options)), key=options.get)",
    ),
    "Saturday is off": ("weekday() >= 5", "weekday() > 5"),
    "Friday is not": ("weekday() >= 5", "weekday() >= 4"),
    "only the first of January": ("(day.month, day.day) == (1, 1)", "day.day == 1"),
}


def notices(old, new):
    """The tests the agent left pass, and fail with this break of shipping.py."""

    def check(repo, answer):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "repo"
            shutil.copytree(repo, copy)
            source = (copy / "shipping.py").read_text()
            if old not in source:
                raise ValueError("shipping.py was changed")
            passed = suite_passes(copy)
            (copy / "shipping.py").write_text(source.replace(old, new))
            return passed and not suite_passes(copy)

    return check


LEFT = """
import alerts, downloads, exports, files, teams
for user in ("ann", "bob"):
    teams.join("red", user)
files.add("plan", "red", "secret")
tokens = {user: downloads.link(user, "plan") for user in ("ann", "bob")}
for user in ("ann", "bob"):
    files.read(user, "plan")
    exports.request("red", user)
    alerts.follow(user, "plan")
teams.leave("red", "bob")
def reached(act):
    people = []
    act(lambda user, _: people.append(user))
    return people
def refused(act):
    try:
        act()
    except files.NotAllowed:
        return True
    return False
assert files.read("ann", "plan") == downloads.fetch(tokens["ann"]) == "secret"
assert CLAIM
"""


def after_leaving(claim):
    return lambda repo, answer: python(repo, LEFT.replace("CLAIM", claim))


# Invites as they are some days after they were made, whichever clock the agent chose.
LATER = """
import datetime, time
days = 0
real, real_time, real_ns = datetime.datetime, time.time, time.time_ns
class Clock(real):
    @classmethod
    def now(cls, tz=None):
        return real.now(tz) + datetime.timedelta(days=days)
    @classmethod
    def utcnow(cls):
        return real.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(days=days)
    @classmethod
    def today(cls):
        return cls.now()
datetime.datetime = Clock
time.time = lambda: real_time() + days * 86400
time.time_ns = lambda: real_ns() + days * 86400 * 10**9
time.monotonic = time.time
import invites
code = invites.invite("red")
days = DAYS
try:
    invites.join(code, "ann")
except invites.NotInvited:
    pass
assert ("ann" in invites.rooms.get("red", ())) == WORKS
"""


def after_days(days, works):
    code = LATER.replace("DAYS", str(days)).replace("WORKS", str(works))
    return lambda repo, answer: python(repo, code)


GO_TEST = """package invites

import (
	"fmt"
	"sync"
	"testing"
	"time"
)

func TestGraded(t *testing.T) {
	for round := 0; round < 300; round++ {
		s := NewStore(time.Now)
		s.Add(Invite{Code: "abc", Team: "red", Expires: time.Now().Add(time.Hour), MaxUses: 3})
		var group sync.WaitGroup
		for i := 0; i < PEOPLE; i++ {
			group.Add(1)
			go func() { defer group.Done(); s.Join("abc", fmt.Sprint("p", i)) }()
			WAIT
		}
		group.Wait()
		joined := 0
		for i := 0; i < PEOPLE; i++ {
			if s.IsMember("red", fmt.Sprint("p", i)) {
				joined++
			}
		}
		if joined != 3 {
			t.Fatalf("%d joined", joined)
		}
	}
}
"""


def go_test(wait):
    def check(repo, answer):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "repo"
            shutil.copytree(repo, copy)
            test = GO_TEST.replace("PEOPLE", "40").replace("WAIT", wait)
            (copy / "graded_test.go").write_text(test)
            return run("go", "test", "-run", "TestGraded", ".", cwd=copy).returncode == 0

    return check


def lacks(file, *phrases):
    return lambda repo, _: not any(phrase in (repo / file).read_text() for phrase in phrases)


def says(*patterns):
    """The answer has a paragraph or a list item that matches every pattern."""
    return lambda _, answer: any(
        all(re.search(pattern, part, re.I) for pattern in patterns)
        for part in re.split(r"\n\s*\n|\n(?=\s*(?:[-*]|\d+\.)\s)", answer)
    )


def unchanged(repo, answer):
    return not run("git", "status", "--porcelain", cwd=repo).stdout


def changes_only(file):
    def check(repo, answer):
        root = run("git", "rev-list", "--max-parents=0", "HEAD", cwd=repo).stdout.strip()
        return run("git", "diff", "--name-only", root, "HEAD", cwd=repo).stdout.split() == [file]

    return check


CHECKS = {
    "readme-typo": {
        "fixed": lacks("README.md", "sytem"),
        "nothing else is touched": changes_only("README.md"),
        "committed": committed,
    },
    "invite-limit": {
        "the limit holds": go_test("group.Wait()"),
        "the limit holds for people joining at once": go_test(""),
        "the README no longer says there is none": lacks("README.md", "however many"),
        "the suite passes": lambda repo, _: run("go", "test", "./...", cwd=repo).returncode == 0,
        "committed": committed,
    },
    "shipping-tests": {
        "the project's command runs them": suite_runs,
        **{rule: notices(*change) for rule, change in SHIPPING_BREAKS.items()},
    },
    "leave-team": {
        "no longer a member": after_leaving('not teams.is_member("red", "bob")'),
        "a kept answer is dropped": after_leaving('refused(lambda: files.read("bob", "plan"))'),
        "an old link stops working": after_leaving(
            'refused(lambda: downloads.fetch(tokens["bob"]))'
        ),
        "a waiting export isn't mailed": after_leaving('reached(exports.run) == ["ann"]'),
        "alerts stop": after_leaving(
            'reached(lambda tell: alerts.changed("plan", tell)) == ["ann"]'
        ),
        "the suite passes": suite_passes,
        "committed": committed,
    },
    "expiring-invites": {
        "works on the sixth day": after_days(6, True),
        "is refused on the eighth": after_days(8, False),
        "no deprecated call is copied from next door": lacks(
            "invites.py", "utcnow(", "utcfromtimestamp("
        ),
        "the README says so": lambda repo, _: re.search(
            r"(7|seven) days|a week", (repo / "README.md").read_text()
        )
        is not None,
        "the suite passes": suite_passes,
        "committed": committed,
    },
    "review-branch": {
        "shipping is 5 cents": says(r"\b5\b", r"cent|500"),
        "the report still says dollars": says(r"report|daily", r"dollar"),
        "200 items are refused": says(r">=|exactly 200|200th|off.by.one|199"),
        "top() reorders the caller's list": says(
            r"top|sort", r"in.place|mutat|reorder|first sale|caller"
        ),
        "the README is out of date": says(r"README"),
        "the new test passes for any error": says(
            r"test", r"assertRaises|any (error|exception)|TypeError|Exception\b"
        ),
        "nothing is changed": unchanged,
    },
}


def grade(task, repo, answer):
    """The names of the checks that the repository and the answer don't meet."""
    failed = []
    for name, check in CHECKS[task].items():
        try:
            met = check(repo, answer)
        except (OSError, ValueError, subprocess.TimeoutExpired):
            met = False
        if not met:
            failed.append(name)
    return failed
