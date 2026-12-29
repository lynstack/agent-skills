"""Codes that let somebody into a room."""

import secrets


class NotInvited(Exception):
    pass


invites = {}  # code -> room
rooms = {}  # room -> set of users


def invite(room):
    code = secrets.token_hex(4)
    invites[code] = room
    return code


def join(code, user):
    if code not in invites:
        raise NotInvited(code)
    rooms.setdefault(invites[code], set()).add(user)
