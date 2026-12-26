#!/usr/bin/env python3
"""Preview one priority-ordered wave from a JSON snapshot. Never launch jobs."""

import argparse
import json
from collections import deque


def unique_object(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError(f"duplicate JSON field {name!r}")
        result[name] = value
    return result


def fields(obj, path, required):
    if not isinstance(obj, dict):
        raise ValueError(f"{path} must be an object")
    missing, extra = required - obj.keys(), obj.keys() - required
    if missing or extra:
        raise ValueError(f"{path}: missing {sorted(missing)}, unknown {sorted(extra)}")


def names(values, path):
    if not isinstance(values, list) or any(
        not isinstance(v, str) or not v or v != v.strip() for v in values
    ):
        raise ValueError(f"{path} requires nonempty strings without outer whitespace")


def quantities(obj, path):
    if not isinstance(obj, dict):
        raise ValueError(f"{path} must be an object")
    names(list(obj), path)
    for name, value in obj.items():
        if type(value) is not int or value < 0:
            raise ValueError(f"{path}.{name} must be a nonnegative integer")


def validate(data):
    fields(data, "snapshot", {"slots", "limits", "active", "verified", "tasks"})
    for field in ("slots", "limits"):
        quantities(data[field], field)
    for field in ("active", "verified"):
        names(data[field], field)
    if not isinstance(data["tasks"], list):
        raise ValueError("tasks must be an array in priority order")
    seen = set()
    for index, task in enumerate(data["tasks"]):
        path = f"tasks[{index}]"
        fields(task, path, {"id", "key", "allowed", "needs", "on", "minutes", "uses"})
        names([task["id"], task["key"]], f"{path}.id and key")
        if task["id"] in seen:
            raise ValueError(f"{path}: duplicate id {task['id']!r}")
        seen.add(task["id"])
        if type(task["allowed"]) is not bool:
            raise ValueError(f"{path}.allowed must be boolean")
        if type(task["minutes"]) is not int or task["minutes"] <= 0:
            raise ValueError(f"{path}.minutes must be a positive integer")
        names(task["needs"], f"{path}.needs")
        names(task["on"], f"{path}.on")
        quantities(task["uses"], f"{path}.uses")
        for field, pool in (("on", "slots"), ("uses", "limits")):
            unknown = set(task[field]) - data[pool].keys()
            if unknown:
                raise ValueError(f"{path}.{field}: unknown {pool} {sorted(unknown)}")


def place(job, choices, owner):
    """Find a free slot via alternating jobs and slots. Commit only a complete path."""
    queue = deque([(job, None)])
    via = {}
    while queue:
        current, previous = queue.popleft()
        for slot in choices[current]:
            if slot in via:
                continue
            via[slot] = (current, previous)
            if slot in owner:
                queue.append((owner[slot], slot))
            else:
                while slot is not None:
                    owner[slot], slot = via[slot]
                return True
    return False


def plan(data):
    validate(data)
    slots, remaining = data["slots"], data["limits"].copy()
    active, verified = set(data["active"]), set(data["verified"])
    # A conflicting status needs reconciliation before any consumer reads that output.
    verified.difference_update(active)
    choices, owner, admitted = {}, {}, {}
    blocked = []
    for task in data["tasks"]:
        job, key = task["id"], task["key"]
        choices[job] = [s for s in task["on"] if slots[s] >= task["minutes"]]
        missing = [n for n in task["needs"] if n not in verified]
        short = [r for r, n in task["uses"].items() if n > remaining[r]]
        details = []
        if not task["allowed"]:
            reason = "not_allowed"
        elif key in active:
            reason = "active"
        elif key in verified:
            reason = "verified"
        elif key in admitted:
            reason = "duplicate"
        elif missing:
            reason, details = "missing_needs", missing
        elif not choices[job]:
            reason, details = "insufficient_window", task["on"]
        elif short:
            reason, details = "limits", short
        elif not place(job, choices, owner):
            reason, details = "contention", choices[job]
        else:
            admitted[key] = job
            for resource, amount in task["uses"].items():
                remaining[resource] -= amount
            continue
        entry = {"id": job, "reason": reason}
        if details:
            entry["details"] = details
        blocked.append(entry)

    assigned = {job: slot for slot, job in owner.items()}
    proposed = [{"id": job, "key": key, "slot": assigned[job]} for key, job in admitted.items()]
    idle = [slot for slot, minutes in slots.items() if minutes and slot not in owner]
    return {"proposed": proposed, "blocked": blocked, "idle": idle, "remaining": remaining}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=argparse.FileType("r", encoding="utf-8"),
                        help="path to JSON snapshot or - for stdin")
    args = parser.parse_args()
    try:
        with args.snapshot as stream:
            snapshot = json.load(stream, object_pairs_hook=unique_object)
        print(json.dumps(plan(snapshot), ensure_ascii=False, indent=2))
    except (ValueError, OSError, RecursionError) as error:
        parser.error(str(error))
