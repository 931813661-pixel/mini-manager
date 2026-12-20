"""Calculate weighted progress from a local JSON file. Python 3.9+."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

STAGES = dict(pending=0, planned=15, implemented=60, tested=80,
              reviewed=90, accepted=100)


def summarize(tasks):
    if not isinstance(tasks, list) or not tasks:
        raise ValueError("tasks must be a non-empty list")
    seen = set()
    rows = []
    for task in tasks:
        if not isinstance(task, dict):
            raise ValueError("task must be an object")
        key = task.get("id")
        if not isinstance(key, str) or not key.strip() or key.strip() in seen:
            raise ValueError("missing or duplicate task id")
        seen.add(key.strip())
        stage = task.get("stage")
        scope = task.get("scope", "original")
        weight = task.get("weight")
        if type(weight) not in (float, int) or not weight > 0:
            raise ValueError(f"{key}: weight must be positive")
        if stage not in STAGES or scope not in ("original", "added"):
            raise ValueError(f"{key}: invalid stage or scope")
        evidence = task.get("evidence", "")
        if stage != "pending" and not (isinstance(evidence, str) and evidence.strip()):
            raise ValueError(f"{key}: evidence required")
        if task.get("blocked") and stage == "accepted":
            raise ValueError(f"{key}: blocked task cannot be accepted")
        rows.append((scope, Fraction(str(weight)), STAGES[stage]))

    def percentage(group):
        return sum(w * pct for _, w, pct in group) // sum(w for _, w, _ in group)

    original = [row for row in rows if row[0] == "original"]
    if not original:
        raise ValueError("missing original scope")
    value = percentage(rows)
    filled = value // 5
    completed = sum(pct == 100 for _, _, pct in rows)
    result = f"{'█' * filled}{'░' * (20 - filled)} {value}% · 已验收 {completed}/{len(rows)}"
    if len(original) < len(rows):
        result += f" · 原计划 {percentage(original)}% · 新增 {len(rows)-len(original)} 项"
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
        print(summarize(data.get("tasks")))
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
