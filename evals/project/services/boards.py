boards = {}  # id -> {"title": str, "owner": str, "members": set}


def can_see(board, user):
    return user in boards[board]["members"]
