"""Tell people when a file they follow changes."""

import access
import files

_followers = {}  # file -> set of users


def follow(user, file):
    if not access.may_open(user, file):
        raise files.NotAllowed
    _followers.setdefault(file, set()).add(user)


def changed(file, notify):
    """Call notify(user, the new content) for each follower."""
    for user in sorted(_followers.get(file, ())):
        notify(user, files.content(file))
