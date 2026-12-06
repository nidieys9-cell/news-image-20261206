"""Copy the finished entry artwork to the requested destination."""

import os
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
source = here / "entry.png"

target_text = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
destination = Path(target_text)

destination.parent.mkdir(parents=True, exist_ok=True)
payload = source.read_bytes()
destination.write_bytes(payload)
print(f"Copied entry artwork to {destination} ({len(payload)} bytes)")
