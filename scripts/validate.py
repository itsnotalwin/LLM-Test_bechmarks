#!/usr/bin/env python3
from pathlib import Path
from ingest import catalog, build_index, read, metadata, validate_pwa_submission, PWA_ID

def main():
    prompts = catalog(Path("prompts"))
    assert read(Path("data/catalog.json")) == prompts, "catalog stale"
    ids = {p["id"] for p in prompts}
    runs = Path("runs")
    for run in runs.iterdir():
        if not run.is_dir():
            continue
        for p in run.iterdir():
            if p.is_dir():
                assert p.name in ids, "orphan/retired challenge still present: " + p.name
                name, pid, _ = metadata(p, ids)
                if pid == PWA_ID:
                    validate_pwa_submission(p)
                assert name == run.name and pid == p.name, "misrouted project"
    assert read(runs / "index.json")["runs"] == build_index(runs, ids), "index stale"
    print("11 canonical prompts and run index validated")

if __name__ == "__main__":
    main()
