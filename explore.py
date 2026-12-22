"""Explore the recorded scheduler experiment with Python alone, without a GPU."""
import argparse
from functools import lru_cache
import json
from pathlib import Path

MASK = 2**32 - 1
PRIME = 16777619


@lru_cache(maxsize=2048)
def stream(value):
    delay = [0] * 1024
    for turn in range(32):
        for slot, previous in enumerate(delay):
            value = ((value ^ (turn * 1024 + slot) ^ previous) * PRIME) & MASK
            delay[slot] = value
    return value


def reduce_tree(inputs):
    """Compute bottom-up from eight slots. None is absent, zero is data."""
    level = [None if x is None else stream(x) for x in inputs]
    count = len(inputs) - inputs.count(None)
    pages = count
    while len(level) > 1:
        parents = []
        for left, right in zip(level[::2], level[1::2]):
            occupancy = int(left is not None) + 2 * int(right is not None)
            if not occupancy:
                parents.append(None)
                continue
            value = 2166136261
            for word in (occupancy, left, right):
                if word is not None:
                    value = ((value ^ word) * PRIME) & MASK
            parents.append(stream(value))
            pages += 1
        level = parents
    ticks = 32 * (3 + (count + 3) // 4)
    return dict(digest=level[0], reference_leaves=count, grants=pages,
                releases=pages, status=(1 << 26) + ticks * 65536 + pages * 257)


def children(word):
    bits = word & 255 or 1
    return [((word ^ i) * PRIME) & MASK if bits & (1 << i) else None for i in range(8)]


def explore(seed):
    first = reduce_tree([seed, None, 2, 3, None, 5, None, 7])
    following = children(first["digest"])
    literal = " ".join("-" if v is None else format(v, "x") for v in following)
    rows = [first, dict(rejected=True, error=0xd0000001),
            reduce_tree(following), reduce_tree(children(stream(2)))]
    return dict(seed=seed, selected_slots=[i for i, v in enumerate(following) if v is not None],
                host_literal=literal, fits_single_command=len(literal) <= 40,
                results=[dict(command=i, **row) for i, row in enumerate(rows, 1)])


def compare(root):
    def read(name):
        return json.loads((root / name).read_bytes())

    baseline = read("scheduler.json")
    runs = [baseline, *read("scheduler-extremes.json")["runs"]]
    if sorted(r["seed"] for r in runs) != [23, 33, 116] or baseline["seed"] != 23:
        raise ValueError("unexpected seed set")
    for r in runs:
        seed = r["seed"]
        commands = [f"{seed:x} - 2 3 - 5 - 7", "%1.2*", "%1*", "%1.3*"]
        if r["commands"] != commands or r["results"] != explore(seed)["results"]:
            raise ValueError(f"scheduler record mismatch for seed {seed}")
    handoff = read("handoff.json")
    words = [r[k] for r in baseline["results"][::2] for k in ("digest", "status")]
    if handoff["seed"] != 23 or handoff["verified_words"] != words:
        raise ValueError("handoff record mismatch")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=23)
    args = parser.parse_args()
    if not 0 <= args.seed <= 255:
        parser.error("seed must be in 0..255")
    compare(Path(__file__).resolve().parent)
    print(json.dumps(dict(mode="offline CPU reference", matched_scheduler_seeds=[23, 33, 116],
                          matched_handoff_words=4, prediction=explore(args.seed)), indent=2))
