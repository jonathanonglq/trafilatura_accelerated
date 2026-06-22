# Contributing

This repository is a performance-focused fork of Trafilatura.

Contributions should preserve the fork's main constraint: improve latency without changing extracted output unless the behavior change is deliberate, documented, and benchmarked.

## Useful Contribution Areas

- profiling and benchmark improvements
- exact faster equivalents for expensive extraction logic
- packaging, CI, and documentation polish
- bug fixes inherited from or compatible with upstream Trafilatura

## Validation Expectations

Before opening a pull request, run:

```bash
python -m pytest
ruff check .
ruff format --check --diff trafilatura tests
```

For extraction changes, compare against the upstream baseline and report:

```text
dataset
row count
mean / p95 latency
same_output_rate
quality metrics, if available
number of output diffs
```

Changes that speed up extraction but introduce unexplained output diffs should be treated as experimental until proven safe.

## Upstream Trafilatura

The upstream project is maintained at:

```text
https://github.com/adbar/trafilatura
```

Where possible, general bug fixes should remain compatible with upstream Trafilatura. This fork should keep attribution and license notices intact.
