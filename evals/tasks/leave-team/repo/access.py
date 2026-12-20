"""Decide who may open a file. Asked many times for each page, so answers are kept."""

import files
import teams

_answers = {}  # (user, file) -> bool


def may_open(user, file):
    key = (user, file)
    if key not in _answers:
        _answers[key] = teams.is_member(files.team_of(file), user)
    return _answers[key]
