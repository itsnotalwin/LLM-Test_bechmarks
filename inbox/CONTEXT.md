# ZIP intake

Only active Core 10 submissions should enter the inbox. `scripts/ingest.py` validates and moves them to immutable `runs/`; rejected inputs get diagnostic sidecars. Historical recovered/rejected batches from the retired 100-prompt suite were removed from active main as part of the user-authorized fresh reset but are recoverable from Git history. Never silently ingest legacy IDs or invent identity metadata.
