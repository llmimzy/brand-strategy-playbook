# Measurement toolkit

Run from the repository root. No packages or credentials required.

```bash
python tools/metrics.py assets data/asset-audit.csv
python tools/metrics.py geo data/geo-audit.csv
python tools/metrics.py contribution 80 100 65 2000
python -m unittest discover -s tests -v
```

- Asset fame = target-brand mentions / respondents exposed. Uniqueness = target mentions / all brand mentions. This implementation uses one target mention per respondent; align study protocol with the original method before benchmarking.
- GEO mention/citation rate = positive runs / all runs; accuracy = correct factual claims / coded factual claims. Aggregate rates are descriptive, not causal. Segment by intent and platform before comparing; synthetic input is not an AI benchmark.
- Contribution = incremental units × unit contribution − campaign cost. Break-even units are returned unrounded; round up for whole-unit planning. A null result indicates an undefined denominator or no positive unit margin. No confidence intervals or causal estimators are included.

All rates are fractions between zero and one. This small toolkit supports teaching and transparent arithmetic; it is not a complete research or attribution platform.
