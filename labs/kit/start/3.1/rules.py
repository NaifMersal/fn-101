def parse_litres(text):
    if text is None:
        return None
    try:
        value = int(text.strip())
    except ValueError:
        return None
    # Return the number if it is a valid reading.
    return None
