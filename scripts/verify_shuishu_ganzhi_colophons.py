#!/usr/bin/env python3
"""Deterministic (Y - 4) mod 60 Ganzhi & IIIF Coordinate Pointer Verifier for Track Z (38 Rescued Shuishu Manuscripts)."""
import csv
from pathlib import Path

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
JIAZI_60 = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]


def gregorian_to_ganzhi(year: int) -> str:
    return JIAZI_60[(year - 4) % 60]


def main() -> None:
    tsv = Path(__file__).resolve().parent.parent / "datasets" / "shuishu_rescued_38_blind_manuscripts.tsv"
    rows = list(csv.DictReader(tsv.open("r", encoding="utf-8"), delimiter="\t"))
    assert len(rows) == 38, f"Expected 38 rescued blind volumes, got {len(rows)}"
    dated_checked = 0
    for r in rows:
        assert r["iiif_manifest_url"].startswith("https://eap.bl.uk/archive-file/"), r["shelfmark"]
        assert r["cover_colophon_iiif_slice_url"].startswith("https://images.eap.bl.uk/"), r["shelfmark"]
        assert len(r["manifest_sha256"]) == 64, r["shelfmark"]
        if r["resolved_gregorian_year"].strip():
            yr = int(r["resolved_gregorian_year"].strip())
            exp_first = r["mod60_expected_ganzhi"].split(";")[0].strip()
            assert gregorian_to_ganzhi(yr) == exp_first, f"Ganzhi mismatch on {r['shelfmark']}: {yr} vs {exp_first}"
            dated_checked += 1
    assert dated_checked >= 14, f"Expected >= 14 dated Ganzhi locks, got {dated_checked}"
    print(f"[PASS] Track Z Shuishu verified: {len(rows)}/38 rescued volumes & {dated_checked} closed-form (Y-4) mod 60 Ganzhi locks (0 raster redistribution).")


if __name__ == "__main__":
    main()
