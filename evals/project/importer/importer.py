def rows(text):
    """Every row of a file as a list of its cells."""
    found = []
    line = ""
    for letter in text:
        if letter == "\n":
            found.append(line.split(","))
            line = ""
        else:
            line += letter
    return found
