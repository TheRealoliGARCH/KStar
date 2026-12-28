# KStar

Research code for explicit, testable models of endogenous cardinality and
institutional architecture.

## Initial scope

The first module provides transparent combinatorial utilities for a specified
set of institution types:

- institution cardinality;
- directed inter-institutional links (excluding self-loops);
- unordered institution pairs;
- square interaction-matrix size;
- finite Cartesian classification cardinality.

These quantities are deliberately kept distinct. In particular, a count of
candidate institutions or directed links does **not** establish a universally
correct equilibrium cardinality K*.

## Run tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

Python 3.10 or later is recommended. The initial core uses only the Python
standard library.
