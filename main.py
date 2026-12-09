"""0/1 Knapsack Blitz: exact solver, fastest method per case.

Reads the only file in /input (<id>.in), writes one answer per
case to /output/<id>.out. Every case meets one of the brief's
bounds, so per case this picks the cheapest exact method:
DP over capacities, DP over values, meet in the middle, or the
trivial sum when every usable item fits. Standard library only.
"""

import os
from bisect import bisect_right


def solve_capacity(items, cap):
    """DP over capacities. Items sharing a weight are pruned first:
    at most cap // w of them can ever be taken, so only the most
    valuable ones of each weight survive."""
    groups = {}
    for w, v in items:
        groups.setdefault(w, []).append(v)
    pruned = []
    for w, values in groups.items():
        keep = cap // w
        if keep < len(values):
            values.sort(reverse=True)
            values = values[:keep]
        pruned.extend((w, v) for v in values)
    dp = [0] * (cap + 1)
    for w, v in pruned:
        # dp[c] = max(dp[c], dp[c - w] + v) for c >= w, as one
        # slice comprehension so the inner loop runs at list speed.
        tail = [a if a >= b + v else b + v
                for a, b in zip(dp[w:], dp)]
        dp[w:] = tail
    return dp[cap]


def solve_value(items, cap, total_value):
    """DP over values: dp[x] = least weight achieving value x."""
    inf = cap + 1
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        tail = [a if a <= b + w else b + w
                for a, b in zip(dp[v:], dp)]
        dp[v:] = tail
    for value in range(total_value, -1, -1):
        if dp[value] <= cap:
            return value
    return 0


def _subsets(items, cap):
    pairs = [(0, 0)]
    for w, v in items:
        pairs += [(pw + w, pv + v) for pw, pv in pairs if pw + w <= cap]
    return pairs


def solve_meet(items, cap):
    """Meet in the middle with a dominated-pair prune on one half."""
    half = len(items) // 2
    left = _subsets(items[:half], cap)
    right = sorted(_subsets(items[half:], cap))
    weights = []
    best_values = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            weights.append(w)
            best_values.append(v)
    answer = 0
    for w, v in left:
        i = bisect_right(weights, cap - w) - 1
        total = v + (best_values[i] if i >= 0 else 0)
        if total > answer:
            answer = total
    return answer


def solve_case(items, cap):
    usable = [(w, v) for w, v in items if w <= cap and v > 0]
    if not usable:
        return 0
    if sum(w for w, _ in usable) <= cap:
        return sum(v for _, v in usable)
    n = len(usable)
    total_value = sum(v for _, v in usable)
    cap_ops = n * cap
    val_ops = n * total_value
    meet_ops = (1 << ((n + 1) // 2)) * 8 if n <= 40 else None
    if meet_ops is not None and meet_ops <= cap_ops and meet_ops <= val_ops:
        return solve_meet(usable, cap)
    if cap_ops <= val_ops:
        return solve_capacity(usable, cap)
    return solve_value(usable, cap, total_value)


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(in_dir)
                   if name.endswith(".in"))
    assert len(names) == 1, names
    with open(os.path.join(in_dir, names[0]), "rb") as fh:
        numbers = list(map(int, fh.read().split()))
    pos = 0
    cases = numbers[pos]
    pos += 1
    answers = []
    assert cases >= 1
    for _ in range(cases):
        count, cap = numbers[pos], numbers[pos + 1]
        pos += 2
        items = [(numbers[pos + 2 * i], numbers[pos + 2 * i + 1])
                 for i in range(count)]
        pos += 2 * count
        answers.append(str(solve_case(items, cap)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = names[0][:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w", encoding="utf-8") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
