# Fork Notice

This repository is a performance-focused fork of Trafilatura.

The upstream project is:

```text
https://github.com/adbar/trafilatura
```

The fork keeps the upstream Python import package name, `trafilatura`, to preserve drop-in compatibility with existing code. The distribution name is changed to `trafilatura-accelerated` so the fork can be identified in packaging tools.

The package is not intended to be installed side-by-side with upstream `trafilatura` in the same Python environment.

## Optimization Scope

The fork currently focuses on default extraction latency:

```text
adaptive fallback comparison bypass
lazy fallback backup preparation
faster exact body candidate selectors
faster exact comment candidate selectors
optional profiling instrumentation
```

Changes are accepted only when they preserve extracted-output parity against the upstream baseline on validation corpora.
