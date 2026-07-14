# Query Normalisation Engine

Users rarely type perfect queries. Sometimes they add extra spaces. Sometimes they mix capital and small letters. Sometimes they add unintended punctuations. Sometimes they do all of these together.

This project solves that problem.

It takes user input. "Cleans" it, or in other words, normalises it. The output that it produces can then be used in search engines, recommendation systems, chatbots or any Natural Language Processing (NLP) pipeline.

This module however was originally developed as part of an AI-powered recipe search engine. However, I have tried to make it generic. I have made it in such a way that it can be reused in any project that requires query processing. The punctuation removal module now uses Unicode character classification insteas of manually maintained punctuation list, making the preprocessing pipeline more robust and language-independent.

# Features

- Converts all characters to lowercase.
- Removes leading and trailing whitespaces.
- Dynamically removes Unicode punctuation using Python's unicodedata module while preserving word boundaries.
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

1. Spelling Correction
2. Synonym mapping
3. Stop-word removal
4. Lemmatization
5. Unicode normalisation.
6. Context-aware synonym mapping using AI/LLMs.