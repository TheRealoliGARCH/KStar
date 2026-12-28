# KStar

Research code for explicit, testable models of endogenous cardinality and
institutional architecture.

## Institutional architecture

The five-institution architecture currently specified by the research programme is:

```python
from kstar import FIVE_INSTITUTION_ARCHITECTURE

print(FIVE_INSTITUTION_ARCHITECTURE.institutions)
# ('Mint', 'Bank', 'Hospital', 'Network', 'Wonder')
```

For five institution types, the complete directed interaction graph without
self-loops has 20 directed links, 10 unordered pairs, and a 5-by-5 interaction
matrix with 25 entries. These are combinatorial counts, not proof of equilibrium.

## Wonder: identity without forced standardisation

Wonder is represented as one institution containing potentially many distinct
wonders. The software preserves the distinction between:

- **Institutional cardinality:** Wonder is one of the five institution types.
- **Wonder-record cardinality:** the number of individually identified wonders
  recorded in a particular registry.

Each wonder has its own identifier. Names need not be unique, and each record
may carry its own optional, non-exhaustive facets and provenance. Similarity
does not trigger automatic merging. Relations are explicitly directed; a
reverse relation is never inferred automatically.

The model intentionally defines no universal wonder score, ranking, or
mandatory common feature vector. It stores observations and relationships
without claiming to encode the whole meaning or value of any wonder.

## Run tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

Python 3.10 or later is recommended. The core uses only the Python standard
library.
