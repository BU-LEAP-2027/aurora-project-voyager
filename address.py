from datetime import date


# Visitors can write anything in the address, so we check it before the page uses it
def read_address(visitor):
    # visitor is a dictionary: ?birthday=2004-05-17 gives {"birthday": "2004-05-17"}
    return {"birth_date": read_date(visitor.get("birthday", ""))}


# Gives back the date, or None if it isn't a real one
def read_date(text):
    try:
        return date.fromisoformat(text).isoformat()
    except ValueError:
        return None
