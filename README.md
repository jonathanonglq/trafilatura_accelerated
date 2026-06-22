# Trafilatura Accelerated

A performance-focused fork of [Trafilatura](https://github.com/adbar/trafilatura), optimized to reduce extraction latency while preserving Trafilatura's public Python API and extraction behavior.

This fork is intended as a drop-in replacement for users who already use Trafilatura for HTML-to-text extraction and want faster default extraction on article-like pages.

## What This Fork Changes

The fork keeps Trafilatura's extraction model intact. The optimizations are targeted at expensive parts of the default extraction path:

| Area | Change | Why it helps |
| --- | --- | --- |
| Fallback comparison | Skips `compare_extraction` only when the primary extraction is clearly strong | Avoids expensive alternate-extractor comparison on confident pages |
| Backup preparation | Builds fallback backup trees lazily | Avoids extra copying and cleaning when fallback comparison is skipped |
| Body selection | Replaces selected expensive body XPath expressions with exact Python equivalents | Reduces XPath/EXSLT regex overhead during candidate selection |
| Comment selection | Replaces two exact comment XPath selectors with Python equivalents | Speeds up comment candidate discovery without broad comment skipping |
| Profiling | Adds optional `TRAFILATURA_PROFILE=1` instrumentation | Makes extraction hotspots measurable without affecting normal runs |

The fork deliberately avoids broad "fast mode" changes. Trafilatura already has options such as `fast=True` and comment/table toggles; these changes are aimed at making the normal default path faster while keeping output parity.

## Benchmark Summary

The optimization was validated against an untouched Trafilatura baseline using split-aware benchmarks. Exact extracted output strings matched the original implementation on every validation row.

| Dataset | Rows | Original mean | Accelerated mean | Mean reduction | Original p95 | Accelerated p95 | p95 reduction | Output diffs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| WCXB dev | 1,497 | 33.528 ms | 25.255 ms | 24.7% | 100.013 ms | 75.434 ms | 24.6% | 0 |
| WCXB test | 511 | 25.297 ms | 20.354 ms | 19.5% | 64.815 ms | 50.620 ms | 21.9% | 0 |
| Trafilatura eval | 960 | 16.089 ms | 14.824 ms | 7.9% | 37.900 ms | 34.319 ms | 9.5% | 0 |

Runtime varies by machine and corpus. The key guarantee tested here is output parity against the original implementation on the validation datasets.

Dataset notes:

- **Trafilatura eval** is Trafilatura's bundled multilingual evaluation corpus. It is represented by `tests/evaldata.json` plus HTML files under `tests/eval/` and `tests/cache/`.
- **WCXB** is an external heldout web-page corpus used during this optimization work. It is not included in this package repository.
- The benchmark table reports results from the accompanying experiment harness, not from upstream `tests/evaluate.py`.

## Installation

Install directly from a clone:

```bash
git clone https://github.com/jonathanonglq/trafilatura_accelerated.git
cd trafilatura_accelerated
python -m pip install -e .
```

Or install from a Git URL:

```bash
python -m pip install "trafilatura-accelerated @ git+https://github.com/jonathanonglq/trafilatura_accelerated.git"
```

This package installs the Python import package as `trafilatura`, so it is not designed to be installed side-by-side with upstream `trafilatura` in the same environment.

From an existing local checkout, run:

```bash
cd /path/to/trafilatura_accelerated
python -m pip install -e .
```

## Usage

Existing Trafilatura code should continue to work:

```python
import trafilatura

html = "<html><body><article><p>Hello from Trafilatura Accelerated.</p></article></body></html>"
text = trafilatura.extract(html)
print(text)
```

The normal command-line entry point is also preserved:

```bash
trafilatura --help
```

This fork additionally provides an explicit alias:

```bash
trafilatura-accelerated --help
```

## Profiling

Profiling is disabled by default. To collect internal phase timings:

```bash
TRAFILATURA_PROFILE=1 python your_script.py
```

The instrumentation records phases such as HTML loading, tree cleaning, comment extraction, body extraction, fallback comparison, and output formatting.

## Compatibility

This fork is based on Trafilatura `2.1.0` and keeps the upstream package/import name, public API, and Apache-2.0 license.

Supported Python versions follow the upstream project metadata: Python 3.10 and newer.

## Development

Install development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run tests:

```bash
python -m pytest
```

Run lint checks:

```bash
ruff check .
ruff format --check --diff trafilatura tests
```

## Attribution

Trafilatura was created and is maintained by Adrien Barbaresi and contributors. This repository is an accelerated fork that preserves the upstream license and attribution.

For upstream documentation and API details, see the original [Trafilatura documentation](https://trafilatura.readthedocs.io/).
