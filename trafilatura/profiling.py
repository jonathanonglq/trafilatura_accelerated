"""
Optional coarse-grained profiling helpers for extraction experiments.

Profiling is disabled by default. Set TRAFILATURA_PROFILE=1 before import
to collect per-document phase timings.
"""

from __future__ import annotations

from contextlib import contextmanager, nullcontext
from contextvars import ContextVar
from os import environ
from time import perf_counter_ns
from typing import Any, Iterator


ENABLED = environ.get("TRAFILATURA_PROFILE", "").lower() in {"1", "true", "yes", "on"}

_CURRENT_PROFILE: ContextVar[dict[str, Any] | None] = ContextVar("trafilatura_profile", default=None)
_LAST_PROFILE: dict[str, Any] | None = None
_PROFILES: list[dict[str, Any]] = []


def start_profile(source: str | None = None) -> object | None:
    "Start a profile for the current extraction and return a reset token."
    if not ENABLED:
        return None
    profile: dict[str, Any] = {
        "source": source,
        "total_ns": 0,
        "phases": {},
        "events": [],
    }
    return _CURRENT_PROFILE.set(profile)


def is_active() -> bool:
    "Return True if a profile is currently active in this context."
    return _CURRENT_PROFILE.get() is not None


def finish_profile(token: object | None = None) -> dict[str, Any] | None:
    "Finish the current extraction profile and store it for inspection."
    if not ENABLED:
        return None

    global _LAST_PROFILE  # pylint:disable=global-statement
    profile = _CURRENT_PROFILE.get()
    if profile is not None:
        _LAST_PROFILE = profile
        _PROFILES.append(profile)
    if token is not None:
        _CURRENT_PROFILE.reset(token)  # type: ignore[arg-type]
    return profile


if not ENABLED:

    def phase(name: str) -> nullcontext[None]:  # pylint:disable=unused-argument
        "Return a minimal no-op context manager when profiling is disabled."
        return nullcontext()

else:

    @contextmanager
    def phase(name: str) -> Iterator[None]:
        "Record elapsed time for a coarse extraction phase."
        profile = _CURRENT_PROFILE.get()
        if profile is None:
            yield
            return

        start = perf_counter_ns()
        try:
            yield
        finally:
            elapsed = perf_counter_ns() - start
            phases = profile["phases"]
            phases[name] = phases.get(name, 0) + elapsed
            if name == "total":
                profile["total_ns"] += elapsed


def event(name: str, value: Any = True) -> None:
    "Record a lightweight diagnostic event for the current extraction."
    if not ENABLED:
        return
    profile = _CURRENT_PROFILE.get()
    if profile is not None:
        profile["events"].append((name, value))


def get_last_profile() -> dict[str, Any] | None:
    "Return the most recently completed extraction profile."
    return _LAST_PROFILE


def get_profiles() -> list[dict[str, Any]]:
    "Return all completed extraction profiles collected in this process."
    return list(_PROFILES)


def clear_profiles() -> None:
    "Clear completed extraction profiles."
    global _LAST_PROFILE  # pylint:disable=global-statement
    _LAST_PROFILE = None
    _PROFILES.clear()
