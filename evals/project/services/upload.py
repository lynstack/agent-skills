def upload(store, name, data):
    """Stores a file and returns its address."""
    store.put(name, data)
    return f"/files/{name}"
