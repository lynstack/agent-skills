"""Exports of all the files of a team, made in the background and mailed."""

import files
import teams

_queue = []  # (team, user)


def request(team, user):
    if not teams.is_member(team, user):
        raise files.NotAllowed
    _queue.append((team, user))


def run(mail):
    """Make every export waiting, and send each with mail(user, {file: content})."""
    while _queue:
        team, user = _queue.pop(0)
        mail(user, {file: files.content(file) for file in files.of_team(team)})
