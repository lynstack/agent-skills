"""Who is signed in."""

import secrets
from datetime import datetime, timedelta

LASTS = timedelta(hours=12)

sessions = {}  # token -> (user, when it was made)


def sign_in(user):
    token = secrets.token_urlsafe()
    sessions[token] = (user, datetime.utcnow())
    return token


def user_of(token):
    """The user of a session, or None when there is none or it has ended."""
    if token not in sessions:
        return None
    user, made = sessions[token]
    if datetime.utcnow() - made >= LASTS:
        del sessions[token]
        return None
    return user
