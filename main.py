import os
from pathlib import Path

ENTRY = (
    "Fry 200g shrimp shells in 1T neutral oil to brick-red, simmer 500ml "
    "dashi 20min; strain 400ml over 2T shoyu+1t mirin, red oil back; "
    "120g kansui noodles 90s, shrimp 60s, soy-cured 6½-min egg, sansho."
)

GATE_LIMIT = 200

assert 1 <= len(ENTRY) + 1 <= GATE_LIMIT, len(ENTRY) + 1
assert "\n" not in ENTRY

out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY + "\n", encoding="utf-8")
