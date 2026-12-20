"""Links that open one file without signing in, for a download manager."""

import secrets

import access
import files

_links = {}  # token -> (user, file)


def link(user, file):
    if not access.may_open(user, file):
        raise files.NotAllowed
    token = secrets.token_urlsafe(16)
    _links[token] = (user, file)
    return token


def fetch(token):
    if token not in _links:
        raise files.NotAllowed
    _, file = _links[token]
    return files.content(file)
