members = {}  # team -> set of users
files = {}  # team -> list of files


def add(team, user):
    members.setdefault(team, set()).add(user)


def leave(team, user):
    members[team].discard(user)


def files_of(user, opened):
    """The files a user sees: those of the teams that were theirs when they signed in."""
    return [file for team in opened[user] for file in files.get(team, [])]
