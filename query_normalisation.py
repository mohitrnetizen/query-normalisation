import unicodedata

def lowercase(query):
    """Convert the query to lowercase."""
    query = query.lower()
    return query

def space_removal(query):
    """Remove leading/trailing spaces and normalize multiple spaces/"""
    query = query.strip()
    query = query.split()
    query = " ".join(query)
    return query

def remove_unicode_punctuation(query):
    """Remove Unicode punctuation and symbols from the query."""
    result = ""
    for i in query:
        if not unicodedata.category(i).startswith(("P","S")):
           result += i
    return result


def tokenize(query):
    """Split the normalized query into individual tokens."""
    query=query.split()
    return query

def normalise_query(query):
    """Perform complete query normalisation and return tokenized output."""
    query = lowercase(query)
    query = remove_unicode_punctuation(query)
    query = space_removal(query)
    query = tokenize(query)

    return query
