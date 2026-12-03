#!/usr/bin/env python3
"""Life Operations Research (Life-OR) Public Self-Test Harness.
Zero external dependencies. Verifies 100-book corpus completeness, YAML frontmatter,
and 12 cross-domain trigger scenarios across SKILL.md and docs/.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_MD = ROOT / "SKILL.md"
CORPUS_MD = ROOT / "docs/04_100_books_corpus.md"

SCENARIOS = [
    ("S01", "OR-Pipelining", ["Critical Path", "Async Pipelining", "Batch Processing", "GTD"]),
    ("S02", "STEM-Heuristics", ["20^\\circ", "Extreme-Case", "Noether", "Dimensional"]),
    ("S03", "STEM-Fallback", ["Inversion", "Brute-Force", "TDD"]),
    ("S04", "Health-Bayes", ["Natural-Frequency Bayes", "7.8%", "Orthogonal Follow-Up"]),
    ("S05", "Health-Longevity", ["Semmelweis", "Input × Output", "Zone-2", "Type-1"]),
    ("S06", "Biz-Doors", ["Type 1 vs Type 2", "Pre-Mortem", "Survivorship"]),
    ("S07", "Biz-Ops", ["Goldratt TOC", "Vickrey", "BATNA"]),
    ("S08", "Life-Comms", ["Blue Eyes Common Knowledge", "NVC", "Separation of Tasks"]),
    ("S09", "Ops-Debug", ["git bisect", "Feynman Ice-Water"]),
    ("S10", "Life-Mindset", ["Stoic Dichotomy", "Anti-PUA", "time ROI"]),
    ("S11", "Evolution-Loop", ["R1", "R2", "R3", "R4", "R5"]),
    ("S12", "Corpus-Link", ["docs/04_100_books_corpus.md"]),
]


def main():
    skill_txt = SKILL_MD.read_text(encoding="utf-8")
    corpus_txt = CORPUS_MD.read_text(encoding="utf-8")

    # 1. Frontmatter check
    fm_ok = bool(re.match(r"^---\nname:\s*life-operations-research\n", skill_txt))
    # 2. 100 books check
    books = sorted(set(re.findall(r"^\|\s*(\d{3})\s*\|", corpus_txt, re.M)))
    books_ok = (len(books) == 100 and books[0] == "001" and books[-1] == "100")
    # 3. 12 scenario checks
    passed = 0
    failed = []
    for sid, domain, keys in SCENARIOS:
        missing = [k for k in keys if k.lower() not in skill_txt.lower()]
        if not missing:
            passed += 1
        else:
            failed.append({"id": sid, "domain": domain, "missing": missing})

    status = "PASS" if (fm_ok and books_ok and passed == len(SCENARIOS)) else "FAIL"
    report = {
        "status": status,
        "frontmatter_ok": fm_ok,
        "books_verified": len(books),
        "scenarios_passed": f"{passed}/{len(SCENARIOS)}",
        "failed": failed,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(0 if status == "PASS" else 1)


if __name__ == "__main__":
    main()
