#!/usr/bin/env python3
"""Save ten memories into a temporary database and search them with FTS."""

import gc
import tempfile
from pathlib import Path

from fast_crewai import AcceleratedSQLiteWrapper

MEMORIES = [
    "deploy checklist: deploy to staging, then deploy to production",
    "deploy the billing service",
    "write the notes for the next deploy and send them to the support team",
    "review the billing report",
    "rotate the staging credentials",
    "summarize customer feedback",
    "update the onboarding guide",
    "plan the quarterly roadmap",
    "archive old support tickets",
    "draft the release announcement",
]


def main() -> None:
    with tempfile.TemporaryDirectory() as directory:
        db = AcceleratedSQLiteWrapper(str(Path(directory) / "memories.db"))
        for i, description in enumerate(MEMORIES):
            db.save_memory(
                task_description=description,
                metadata={"position": i},
                datetime="2026-01-01T00:00:00Z",
                score=float(i),
            )
        # With the Rust extension, results are in BM25 order and a lower rank is a
        # better match. The Python fallback does not rank, so every rank is 0.0.
        for result in db.search_memories_fts("deploy", limit=5):
            print(f"{result['rank']:.3f}", result["task_description"])
        # Release the database before TemporaryDirectory removes the directory;
        # Windows refuses to delete an open database file. The Python fallback only
        # closes its connections when they are garbage collected.
        del db
        gc.collect()


if __name__ == "__main__":
    main()
