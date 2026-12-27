"""
Utility functions for the CrewAI Rust integration.

This module provides helper functions and configuration utilities
for working with the Rust components.
"""

import os
from typing import Optional

from ._constants import HAS_ACCELERATION_IMPLEMENTATION


def is_acceleration_available() -> bool:
    """
    Check if the Rust implementation is available.

    Returns:
        True if Rust components are available, False otherwise
    """
    return HAS_ACCELERATION_IMPLEMENTATION


def is_rust_available() -> bool:
    """
    Check whether the compiled Rust extension (``fast_crewai._core``) imported.

    Same answer as :func:`is_acceleration_available`; this name is the one the
    test suite uses to decide whether Rust-path tests can run.

    Returns:
        True if the Rust extension is importable, False otherwise
    """
    return HAS_ACCELERATION_IMPLEMENTATION


def get_acceleration_status() -> dict:
    """
    Get detailed status information about Rust components.

    Returns:
        Dictionary with status information for each component
    """
    status = {"available": HAS_ACCELERATION_IMPLEMENTATION, "components": {}}

    if HAS_ACCELERATION_IMPLEMENTATION:
        try:
            from ._core import (
                AgentMessage,
                RustMemoryStorage,
                RustSQLiteWrapper,
                RustTaskExecutor,
                RustToolExecutor,
            )

            status["components"] = {
                "memory": True,
                "tools": True,
                "tasks": True,
                "serialization": True,
                "database": True,
            }
        except ImportError:
            # Try to identify which components are missing
            status["components"] = {
                "memory": False,
                "tools": False,
                "tasks": False,
                "serialization": False,
                "database": False,
            }

            # This is a simplified check - in practice, you'd want more detailed checking
            try:
                from ._core import RustMemoryStorage  # noqa: F401

                status["components"]["memory"] = True
            except ImportError:
                pass

            try:
                from ._core import RustToolExecutor  # noqa: F401

                status["components"]["tools"] = True
            except ImportError:
                pass

            try:
                from ._core import RustTaskExecutor  # noqa: F401

                status["components"]["tasks"] = True
            except ImportError:
                pass

            try:
                from ._core import AgentMessage  # noqa: F401

                status["components"]["serialization"] = True
            except ImportError:
                pass

            try:
                from ._core import RustSQLiteWrapper  # noqa: F401

                status["components"]["database"] = True
            except ImportError:
                pass

    return status


def configure_accelerated_components(
    memory: Optional[bool] = None,
    tools: Optional[bool] = None,
    tasks: Optional[bool] = None,
    serialization: Optional[bool] = None,
    database: Optional[bool] = None,
) -> None:
    """
    Configure which Rust components to use via environment variables.

    Args:
        memory: Whether to use Rust memory storage
        tools: Whether to use Rust tool execution
        tasks: Whether to use Rust task execution
        serialization: Whether to use Rust serialization
        database: Whether to use Rust database operations
    """
    if memory is not None:
        os.environ["FAST_CREWAI_MEMORY"] = "true" if memory else "false"

    if tools is not None:
        os.environ["FAST_CREWAI_TOOLS"] = "true" if tools else "false"

    if tasks is not None:
        os.environ["FAST_CREWAI_TASKS"] = "true" if tasks else "false"

    if serialization is not None:
        os.environ["FAST_CREWAI_SERIALIZATION"] = "true" if serialization else "false"

    if database is not None:
        os.environ["FAST_CREWAI_DATABASE"] = "true" if database else "false"


def get_performance_improvements() -> dict:
    """
    Describe what each accelerated component does.

    No multipliers are claimed here; run ``fast-crewai bench`` or see
    BENCHMARK.md for measured numbers.
    """
    return {
        "memory": {
            "improvement": "measured by fast-crewai bench",
            "description": "Rust memory storage with SQLite FTS5 search and cosine similarity",
        },
        "tools": {
            "improvement": "measured by fast-crewai bench",
            "description": "Rust tool executor with argument validation and result caching",
        },
        "tasks": {
            "improvement": "measured by fast-crewai bench",
            "description": "Rust dependency graph and execution ordering",
        },
        "serialization": {
            "improvement": "measured by fast-crewai bench",
            "description": "Rust AgentMessage serialization with JSON",
        },
        "database": {
            "improvement": "measured by fast-crewai bench",
            "description": "Rust SQLite wrapper with connection pooling",
        },
    }


def benchmark_comparison(component: str) -> dict:
    """Deprecated: returns an empty dict. Use ``fast-crewai bench`` instead."""
    import warnings

    warnings.warn(
        "benchmark_comparison() is deprecated; run 'fast-crewai bench' for measured results",
        DeprecationWarning,
        stacklevel=2,
    )
    return {}


def get_environment_info() -> dict:
    """
    Get information about the current environment configuration.

    Returns:
        Dictionary with environment configuration information
    """
    return {
        "FAST_CREWAI_MEMORY": os.getenv("FAST_CREWAI_MEMORY", "auto"),
        "FAST_CREWAI_TOOLS": os.getenv("FAST_CREWAI_TOOLS", "auto"),
        "FAST_CREWAI_TASKS": os.getenv("FAST_CREWAI_TASKS", "auto"),
        "FAST_CREWAI_SERIALIZATION": os.getenv("FAST_CREWAI_SERIALIZATION", "auto"),
        "FAST_CREWAI_DATABASE": os.getenv("FAST_CREWAI_DATABASE", "auto"),
        "rust_available": HAS_ACCELERATION_IMPLEMENTATION,
    }
