#!/usr/bin/env python3
"""Deterministic Stage212 acceptance check; standard library only."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREDICTIONS = ROOT / "reports" / "Stage211_all_model_predictions.csv"
ACCEPTANCE = ROOT / "reports" / "Stage212_acceptance.json"
EXPECTED_DRAW = {"04", "12", "17", "28", "34"}
EXPECTED_MODELS = {
    "V1-Rebuild-1-CR1": ("positive", 0, 0),
    "V2-New-1-CR1": ("positive", 0, 0),
    "AI-1-Legacy-CR1": ("positive", 2, 2),
    "AI-1-TieSeed-CR1": ("positive", 2, 2),
    "AI-2-19F-CR1": ("positive", 2, 2),
    "AI-3-Full4036-CR1": ("positive", 2, 2),
}

def numbers(value, label, expected_count=5):
    parts = value.split()
    if len(parts) != expected_count or len(set(parts)) != expected_count:
        raise AssertionError(f"{label}: expected {expected_count} unique numbers")
    if any(not p.isdigit() or not 1 <= int(p) <= 39 or len(p) != 2 for p in parts):
        raise AssertionError(f"{label}: invalid 01-39 number format")
    return parts

def main():
    acceptance = json.loads(ACCEPTANCE.read_text(encoding="utf-8"))
    draw_list = acceptance["draw_numbers"]
    if set(draw_list) != EXPECTED_DRAW or len(draw_list) != 5:
        raise AssertionError("draw_numbers differ from the pinned Stage212 result")
    draw = set(draw_list)

    with PREDICTIONS.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 7:
        raise AssertionError(f"expected 7 locked model rows, got {len(rows)}")

    by_id = {}
    for row in rows:
        model_id = row["model_id"]
        if model_id in by_id:
            raise AssertionError(f"duplicate model row: {model_id}")
        if row["hits_next_draw"] != "SEALED":
            raise AssertionError(f"pre-draw source was altered: {model_id}")
        a5 = numbers(row["A5"], f"{model_id}.A5")
        b5 = numbers(row["B5"], f"{model_id}.B5")
        pool10 = numbers(row["Pool10"], f"{model_id}.Pool10", expected_count=10)
        if set(a5) & set(b5):
            raise AssertionError(f"A5/B5 overlap: {model_id}")
        if set(pool10) != set(a5 + b5) or len(pool10) != 10:
            raise AssertionError(f"Pool10 is not the A5/B5 union: {model_id}")
        by_id[model_id] = (row["direction"], set(a5), set(b5), set(pool10))

    if set(by_id) != set(EXPECTED_MODELS) | {"R3-New-1-CR1"}:
        raise AssertionError("model roster differs from the seven-model Stage211 lock")

    positive_union = set()
    positive_total_hits = 0
    for model_id, (direction, a5, b5, pool10) in by_id.items():
        if model_id == "R3-New-1-CR1":
            if direction != "reverse":
                raise AssertionError("R3 direction must remain reverse")
            continue
        if direction != "positive":
            raise AssertionError(f"positive model direction mismatch: {model_id}")
        expected_direction, expected_a_hits, expected_b_hits = EXPECTED_MODELS[model_id]
        actual_a_hits = len(a5 & draw)
        actual_b_hits = len(b5 & draw)
        actual_pool_hits = len(pool10 & draw)
        expected = acceptance["models"][model_id]
        if expected["direction"] != expected_direction:
            raise AssertionError(f"direction mismatch in acceptance: {model_id}")
        if (actual_a_hits, actual_b_hits, actual_pool_hits) != (
            expected_a_hits if model_id == "AI-3-Full4036-CR1" else 0,
            expected_b_hits if model_id != "AI-3-Full4036-CR1" else 0,
            expected_a_hits + expected_b_hits,
        ):
            raise AssertionError(f"unexpected computed hit counts: {model_id}")
        if expected["A5_hits"] != actual_a_hits or expected["B5_hits"] != actual_b_hits:
            raise AssertionError(f"A5/B5 acceptance mismatch: {model_id}")
        if expected["Pool10_hits"] != actual_pool_hits:
            raise AssertionError(f"Pool10 acceptance mismatch: {model_id}")
        matched = sorted(pool10 & draw, key=int)
        if sorted(expected["matched"], key=int) != matched:
            raise AssertionError(f"matched-number mismatch: {model_id}")
        positive_union |= pool10
        positive_total_hits += actual_pool_hits

    r3_id = "R3-New-1-CR1"
    r3_direction, r3_a5, r3_b5, r3_pool = by_id[r3_id]
    r3_expected = acceptance["models"][r3_id]
    false_a = sorted(r3_a5 & draw, key=int)
    false_b = sorted(r3_b5 & draw, key=int)
    false_all = sorted(r3_pool & draw, key=int)
    correct_exclusions = len(r3_pool - draw)
    rate = correct_exclusions / 10
    if r3_direction != "reverse" or r3_expected["direction"] != "reverse":
        raise AssertionError("R3 must be reverse")
    if false_a != [] or false_b != ["17", "28"] or false_all != ["17", "28"]:
        raise AssertionError("R3 false-exclusion intersections mismatch")
    if r3_expected["A5_false_exclusions"] != len(false_a):
        raise AssertionError("R3 A5 false-exclusion count mismatch")
    if r3_expected["B5_false_exclusions"] != len(false_b):
        raise AssertionError("R3 B5 false-exclusion count mismatch")
    if r3_expected["excluded10_false_exclusions"] != len(false_all):
        raise AssertionError("R3 excluded-10 false-exclusion count mismatch")
    if r3_expected["correct_exclusions"] != correct_exclusions:
        raise AssertionError("R3 correct-exclusion count mismatch")
    if abs(r3_expected["correct_exclusion_rate"] - rate) > 1e-12:
        raise AssertionError("R3 correct-exclusion rate mismatch")
    if sorted(r3_expected["false_excluded"], key=int) != false_all:
        raise AssertionError("R3 false-excluded list mismatch")

    overlap = sorted(r3_pool & positive_union, key=int)
    conflicts = sorted(r3_pool & positive_union & draw, key=int)
    if sorted(acceptance["r3_positive_overlap_pre_draw"], key=int) != overlap:
        raise AssertionError("R3/positive overlap ledger mismatch")
    if sorted(acceptance["r3_drawn_overlap_conflicts"], key=int) != conflicts:
        raise AssertionError("R3/positive drawn conflict ledger mismatch")
    if positive_total_hits != acceptance["positive_pool10_total_hits"]:
        raise AssertionError("aggregate positive hit total mismatch")
    if sorted(positive_union & draw, key=int) != sorted(
        acceptance["positive_pool10_union_covered"], key=int
    ):
        raise AssertionError("positive union coverage mismatch")
    if sorted(draw - positive_union, key=int) != sorted(
        acceptance["positive_pool10_union_missed"], key=int
    ):
        raise AssertionError("positive union miss list mismatch")

    if acceptance["production_authorized"] is not False:
        raise AssertionError("Stage212 must not authorize Production")
    print("STAGE212_ACCEPTANCE_PASS")
    print(f"positive_pool10_total_hits={positive_total_hits}")
    print(f"positive_union_covered={len(positive_union & draw)}/5")
    print(f"R3_correct_exclusions={correct_exclusions}/10 ({rate:.0%})")
    print(f"R3_false_exclusions={','.join(false_all)}")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"STAGE212_ACCEPTANCE_FAIL: {exc}", file=sys.stderr)
        raise
