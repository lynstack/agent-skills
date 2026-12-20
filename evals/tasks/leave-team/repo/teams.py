"""Teams and who is in them."""

members = {}  # team -> set of users


def join(team, user):
    members.setdefault(team, set()).add(user)


def is_member(team, user):
    return user in members.get(team, set())
