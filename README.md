# Query Normalisation

Users rarely type perfect queries. Sometimes they add extra spaces. Sometimes they mix capital and small letters. Sometimes they add unintended punctuations. Sometimes they do all of these together.

This project solves that problem.

It takes user input. "Cleans" it, or in other words, normalises it. The output that it produces can then be used in search engines, recommendation systems, chatbots or any Natural Language Processing (NLP) pipeline.

This module however was originally developed as part of an AI-powered recipe search engine. However, I have tried to make it generic. I have made it in such a way that it can be reused in any project that requires query processing.

# Features

- Converts all characters to lowercase.
- Removes leading and trailing whitespaces.
- Removes punctuation while preserving word boundaries.
- Normalizes multiple spaces into a single space.
- Tokenizes the normalised query into individual words.
- Uses only Python's standard library with no external dependencies.
- Designed to be modular and reusable across different applications.

# Example Usage

```python
from query_normalisation import normalise_query

query = "  CHICKEN---Biryani!!  "

tokens = normalise_query(query)

print(tokens)
```

Output:

```text
['chicken', 'biryani']
```

# Applications

1. Search Engines
2. Recommendation Systems
3. Chatbots
4. AI assistants
5. Text preprocessing

# Future Improvements

1. Regional Language Mapping
2. Spelling Correction
3. Synonym mapping
4. Stop-word removal
5. Lemmatization
5. Unicode normalisation.