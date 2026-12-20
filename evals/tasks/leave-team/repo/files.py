"""The files of each team."""

_files = {}  # file -> (team, content)


class NotAllowed(Exception):
    pass


def add(file, team, content):
    _files[file] = (team, content)


def team_of(file):
    return _files[file][0]


def of_team(team):
    return sorted(file for file, (owner, _) in _files.items() if owner == team)


def content(file):
    return _files[file][1]


def read(user, file):
    import access

    if not access.may_open(user, file):
        raise NotAllowed
    return content(file)
