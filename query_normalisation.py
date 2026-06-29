query = input("Enter Your Query: ")

def lowercase(query):
    query = query.lower()
    return query

def space_removal(query):
    query = query.strip()
    query = query.split()
    query = " ".join(query)
    return query

def remove_punctuation(query):
    punctuations = [",",".",";","/","!","?",":","-","\""]
    result = ""
    for i in query:
        if i in punctuations:
            i = " "
            result += i
        else:
            result += i
    
    return result


def tokenize(query):
    query=query.split()
    return query

def normalise_query(query):
    query = lowercase(query)
    query = remove_punctuation(query)
    query = space_removal(query)
    query = tokenize(query)

    return query

print(normalise_query(query))
